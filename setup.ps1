Write-Host ""
Write-Host "========================================="
Write-Host "      MailCenter Project Creator"
Write-Host "========================================="
Write-Host ""

# Klasörler
$folders = @(
    "app",
    "app\routes",
    "app\services",
    "app\models",
    "app\database",
    "app\templates",
    "app\static",
    "app\static\css",
    "app\static\js",
    "app\static\images",
    "app\utils",
    "data",
    "logs",
    "uploads",
    "backups"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path $folder | Out-Null
}

# Python dosyaları
$pythonFiles = @(
    "main.py",
    "app\__init__.py",

    "app\routes\__init__.py",
    "app\routes\auth.py",
    "app\routes\dashboard.py",
    "app\routes\accounts.py",

    "app\services\__init__.py",
    "app\services\imap_service.py",
    "app\services\smtp_service.py",

    "app\models\__init__.py",
    "app\models\user.py",
    "app\models\account.py",

    "app\database\__init__.py",
    "app\database\db.py",

    "app\utils\__init__.py",
    "app\utils\security.py"
)

foreach ($file in $pythonFiles) {
    if (!(Test-Path $file)) {
        New-Item -ItemType File -Path $file | Out-Null
    }
}

# HTML dosyaları
$htmlFiles = @(
    "app\templates\login.html",
    "app\templates\dashboard.html",
    "app\templates\accounts.html"
)

foreach ($file in $htmlFiles) {
    if (!(Test-Path $file)) {
        New-Item -ItemType File -Path $file | Out-Null
    }
}

# CSS
if (!(Test-Path "app\static\css\style.css")) {
    New-Item -ItemType File "app\static\css\style.css" | Out-Null
}

# JavaScript
if (!(Test-Path "app\static\js\app.js")) {
    New-Item -ItemType File "app\static\js\app.js" | Out-Null
}

# Kök dosyalar
$rootFiles = @(
    ".env",
    "requirements.txt",
    "README.md"
)

foreach ($file in $rootFiles) {
    if (!(Test-Path $file)) {
        New-Item -ItemType File -Path $file | Out-Null
    }
}

Write-Host ""
Write-Host "========================================="
Write-Host " MailCenter Project Created Successfully"
Write-Host "========================================="
Write-Host ""

tree /F