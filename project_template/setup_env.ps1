# PPT Video Generator - Environment Setup Script (PowerShell)
# Auto-detect environment, skip if exists, create if not

param(
    [string]$SkillDir = $PSScriptRoot,
    [string]$EnvDir = "ppt-video-env"
)

Write-Host "============================================================"
Write-Host "PPT Video Generator - Environment Setup"
Write-Host "============================================================"

# Get skill directory (parent of script directory)
$SkillDir = Split-Path $PSScriptRoot -Parent
Write-Host "[Setup] Skill directory: $SkillDir"

# Environment directory
$EnvDir = Join-Path $PWD $EnvDir
Write-Host "[Setup] Environment directory: $EnvDir"

# Check if environment exists
$VenvDir = Join-Path $EnvDir ".venv"
$ServicesDir = Join-Path $EnvDir "services"
$MainPy = Join-Path $EnvDir "main.py"
$ConfigPy = Join-Path $EnvDir "config.py"

$EnvExists = (Test-Path $EnvDir) -and (Test-Path $VenvDir) -and (Test-Path $ServicesDir) -and (Test-Path $MainPy)

if ($EnvExists) {
    Write-Host ""
    Write-Host "[Setup] Environment ready, skipping initialization"
} else {
    Write-Host ""
    Write-Host "[Setup] Environment not ready, creating..."

    # Create directory structure
    Write-Host "[Setup] Creating directories..."
    New-Item -ItemType Directory -Force -Path $EnvDir | Out-Null
    New-Item -ItemType Directory -Force -Path $ServicesDir | Out-Null
    New-Item -ItemType Directory -Force -Path (Join-Path $EnvDir "content") | Out-Null
    New-Item -ItemType Directory -Force -Path (Join-Path $EnvDir "output") | Out-Null

    # Copy script files
    Write-Host "[Setup] Copying script files..."
    $ScriptsDir = Join-Path $SkillDir "scripts"
    Copy-Item -Path (Join-Path $ScriptsDir "*.py") -Destination $ServicesDir -Force

    # Copy config files
    Write-Host "[Setup] Copying config files..."
    $TemplateDir = Join-Path $SkillDir "project_template"
    Copy-Item -Path (Join-Path $TemplateDir "config.py") -Destination $EnvDir -Force
    Copy-Item -Path (Join-Path $TemplateDir "pyproject.toml") -Destination $EnvDir -Force
    Copy-Item -Path (Join-Path $TemplateDir "main.py") -Destination $EnvDir -Force
    Copy-Item -Path (Join-Path $TemplateDir "estimate_duration.py") -Destination $EnvDir -Force

    # Run uv sync
    Write-Host ""
    Write-Host "[Setup] Installing dependencies (uv sync)..."
    Push-Location $EnvDir
    try {
        uv sync
        Write-Host "[Setup] uv sync completed"
    } catch {
        Write-Host "[Setup] uv sync failed: $_"
        Write-Host "[Setup] Please install uv: https://docs.astral.sh/uv/"
        Pop-Location
        exit 1
    }
    Pop-Location
}

# Check Playwright browser (detect existing chromium)
Write-Host ""
Write-Host "[Setup] Checking Playwright Chromium browser..."
$LocalAppData = $env:LOCALAPPDATA
$PlaywrightDir = Join-Path $LocalAppData "ms-playwright"

if (Test-Path $PlaywrightDir) {
    # Find chromium directories (exclude headless_shell)
    $ChromiumDirs = Get-ChildItem -Path $PlaywrightDir -Filter "chromium-*" -Directory | Where-Object { $_.Name -notlike "*headless*" }
    if ($ChromiumDirs.Count -gt 0) {
        $FoundChrome = $false
        foreach ($ChromiumDir in $ChromiumDirs) {
            # Try both chrome-win64 and chrome-win directory names
            $ChromeExe64 = Join-Path $ChromiumDir.FullName "chrome-win64\chrome.exe"
            $ChromeExe32 = Join-Path $ChromiumDir.FullName "chrome-win\chrome.exe"
            if (Test-Path $ChromeExe64) {
                Write-Host "[Setup] Chromium browser found: $($ChromiumDir.Name) (chrome-win64)"
                $FoundChrome = $true
                break
            } elseif (Test-Path $ChromeExe32) {
                Write-Host "[Setup] Chromium browser found: $($ChromiumDir.Name) (chrome-win)"
                $FoundChrome = $true
                break
            }
        }
        if (-not $FoundChrome) {
            Write-Host "[Setup] Chrome executable not found in any chromium directory"
            Write-Host "[Setup] Please install: cd ppt-video-env && uv run playwright install chromium"
        }
    } else {
        Write-Host "[Setup] No chromium directory found"
        Write-Host "[Setup] Please install: cd ppt-video-env && uv run playwright install chromium"
    }
} else {
    Write-Host "[Setup] Playwright directory not found: $PlaywrightDir"
    Write-Host "[Setup] Please install: cd ppt-video-env && uv run playwright install chromium"
}

# Done
Write-Host ""
Write-Host "============================================================"
Write-Host "Environment setup completed!"
Write-Host "============================================================"
Write-Host ""
Write-Host "Next steps:"
Write-Host "  1. Create content file: ppt-video-env/content/<topic>_slides.py"
Write-Host "  2. Generate video:"
Write-Host "     cd ppt-video-env"
Write-Host "     uv run python main.py --content content/<topic>_slides.py --output output/<topic> --clean"