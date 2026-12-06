param(
    [Parameter(Mandatory = $true)]
    [string]$VivadoBin,
    [ValidateSet('tb_shared_poly_multiplier', 'tb_encrypt', 'tb_board1_send',
                 'tb_board1_top', 'tb_board1_top_live', 'tb_decryption_ntt')]
    [string[]]$Tests = @('tb_shared_poly_multiplier', 'tb_encrypt', 'tb_board1_send', 'tb_decryption_ntt',
                         'tb_board1_top', 'tb_board1_top_live')
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent   # sim/scripts -> repo root
$rtl = Join-Path $repo 'rtl'
$memDirs = @((Join-Path $repo 'mem'), (Join-Path $repo 'sim/vectors'))
$run = Join-Path $repo '.crypto.sim'
New-Item -ItemType Directory -Path $run -Force | Out-Null

# Stage only public encryption inputs. Local Board 2 secret files are not copied.
# They are staged under crypto/... in the run folder because the RTL defaults
# KEY_DIR / NOISE_DIR and the testbenches use those relative paths.
foreach ($relative in @('crypto/keys/board1', 'crypto/test_vectors/noise',
                         'crypto/test_vectors/ciphertext')) {
    $destination = Join-Path $run $relative
    New-Item -ItemType Directory -Path $destination -Force | Out-Null
    Get-ChildItem -LiteralPath (Join-Path $repo "software/$relative") -File |
        Copy-Item -Destination $destination
}
foreach ($dir in $memDirs) {
    Get-ChildItem -LiteralPath $dir -Filter '*.mem' | Copy-Item -Destination $run
}

function Invoke-Xilinx([string]$Tool, [string[]]$ToolArgs) {
    & (Join-Path $VivadoBin "$Tool.bat") @ToolArgs
    if ($LASTEXITCODE -ne 0) { throw "$Tool failed with exit code $LASTEXITCODE" }
}

Push-Location $run
try {
    $sources = @(Get-ChildItem -LiteralPath $rtl -Recurse -Filter '*.v' | ForEach-Object FullName)
    $sources += Join-Path $repo 'sim/tb/crypto/tb_decryption_ntt.v'
    $benches = @(Get-ChildItem -LiteralPath (Join-Path $repo 'sim/tb'), (Join-Path $repo 'sim/models') `
                     -Recurse -Filter '*.sv' | ForEach-Object FullName)
    Invoke-Xilinx 'xvhdl' @('--work', 'xil_defaultlib', (Join-Path $rtl 'vendor/Ps2Interface.vhd'),
                           (Join-Path $rtl 'vendor/Mouse_Control.vhd'))
    Invoke-Xilinx 'xvlog' (@('--work', 'xil_defaultlib') + $sources)
    Invoke-Xilinx 'xvlog' (@('--work', 'xil_defaultlib', '--sv') + $benches)
    foreach ($test in $Tests) {
        if ($test -in @('tb_board1_top', 'tb_board1_top_live')) {
            $pattern = if ($test -eq 'tb_board1_top_live') { 'top_0_*.mem' } else { 'top_1_*.mem' }
            # These are generated captures inside the fixed workspace run directory.
            Get-ChildItem -LiteralPath $run -Filter $pattern -File | Remove-Item
        }
        Invoke-Xilinx 'xelab' @('-mt', '2', '-debug', 'typical', '-s', $test, "xil_defaultlib.$test")
        # Captures also allow Python to check live-noise RTL ciphertext below.
        Invoke-Xilinx 'xsim' @($test, '-runall', '-onfinish', 'quit', '-log', "$test.log",
                              '-testplusarg', 'capture_live', '-testplusarg', 'capture_top')
        $log = Get-Content -LiteralPath "$test.log" -Raw
        if ($log -match '(?im)^\s*(Fatal:|Error:|FAIL\b|TIMEOUT:)' -or $log -notmatch 'PASS:') {
            throw "$test did not pass; see $run/$test.log"
        }
    }
    if ($Tests -contains 'tb_encrypt' -or $Tests -contains 'tb_board1_top_live') {
        & python -B (Join-Path $PSScriptRoot 'check_crypto_captures.py') --run-dir $run --tests $Tests
        if ($LASTEXITCODE -ne 0) { throw 'Python ciphertext verification failed' }
    }
    Write-Host "PASS: requested crypto regressions completed. Logs: $run"
} finally {
    Pop-Location
}
