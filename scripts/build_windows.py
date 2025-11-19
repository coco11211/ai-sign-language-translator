"""
Windows Build Script
Creates standalone Windows executable using PyInstaller
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / 'src'))


def clean_build_dirs():
    """Clean previous build directories"""
    print("Cleaning previous build directories...")
    dirs_to_clean = ['build', 'dist', '__pycache__']

    for dir_name in dirs_to_clean:
        dir_path = project_root / dir_name
        if dir_path.exists():
            shutil.rmtree(dir_path)
            print(f"  Removed {dir_name}/")

    # Clean .spec files
    for spec_file in project_root.glob('*.spec'):
        spec_file.unlink()
        print(f"  Removed {spec_file.name}")


def build_executable():
    """Build Windows executable with PyInstaller"""
    print("\nBuilding Windows executable...")

    # PyInstaller command
    cmd = [
        'pyinstaller',
        '--name=AISignLanguageTranslator',
        '--windowed',  # No console window
        '--onefile',  # Single executable
        '--clean',
        '--noconfirm',
        f'--icon={project_root}/src/ai_sign_translator/resources/icons/app_icon.ico',
        '--add-data=src/ai_sign_translator/resources;resources',
        '--hidden-import=cv2',
        '--hidden-import=mediapipe',
        '--hidden-import=tensorflow',
        '--hidden-import=numpy',
        '--hidden-import=sklearn',
        '--hidden-import=PIL',
        '--hidden-import=yaml',
        '--hidden-import=loguru',
        '--collect-all=mediapipe',
        '--collect-all=tensorflow',
        '--exclude-module=matplotlib',
        '--exclude-module=scipy',
        '--exclude-module=pandas',
        str(project_root / 'src' / 'ai_sign_translator' / 'main.py'),
    ]

    # Run PyInstaller
    result = subprocess.run(cmd, cwd=project_root)

    if result.returncode != 0:
        print("ERROR: Build failed!")
        return False

    print("Build completed successfully!")
    return True


def create_installer_script():
    """Create Inno Setup installer script"""
    print("\nCreating installer script...")

    installer_script = f"""
; AI Sign Language Translator - Inno Setup Script
; Production Windows 11 Installer

#define MyAppName "AI Sign Language Translator"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "AI Sign Language Team"
#define MyAppURL "https://github.com/coco11211/ai-sign-language-translator"
#define MyAppExeName "AISignLanguageTranslator.exe"

[Setup]
AppId={{{{8F6D9B2A-3C4E-4B5F-9A1D-2E7C8F9B0A3D}}}}
AppName={{#MyAppName}}
AppVersion={{#MyAppVersion}}
AppPublisher={{#MyAppPublisher}}
AppPublisherURL={{#MyAppURL}}
AppSupportURL={{#MyAppURL}}
AppUpdatesURL={{#MyAppURL}}
DefaultDirName={{autopf}}\\{{#MyAppName}}
DefaultGroupName={{#MyAppName}}
AllowNoIcons=yes
LicenseFile={project_root}\\LICENSE
OutputDir={project_root}\\dist\\installer
OutputBaseFilename=AISignLanguageTranslator_Setup_v1.0.0
SetupIconFile={project_root}\\src\\ai_sign_translator\\resources\\icons\\app_icon.ico
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
MinVersion=10.0.22000
VersionInfoVersion=1.0.0
VersionInfoCompany={{#MyAppPublisher}}
VersionInfoDescription=AI Sign Language Translator Setup
VersionInfoCopyright=Copyright (C) 2024
UninstallDisplayIcon={{app}}\\{{#MyAppExeName}}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{{cm:CreateDesktopIcon}}"; GroupDescription: "{{cm:AdditionalIcons}}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{{cm:CreateQuickLaunchIcon}}"; GroupDescription: "{{cm:AdditionalIcons}}"; Flags: unchecked; OnlyBelowVersion: 6.1; Check: not IsAdminInstallMode

[Files]
Source: "{project_root}\\dist\\{{#MyAppExeName}}"; DestDir: "{{app}}"; Flags: ignoreversion
Source: "{project_root}\\README.md"; DestDir: "{{app}}"; Flags: ignoreversion
Source: "{project_root}\\LICENSE"; DestDir: "{{app}}"; Flags: ignoreversion

[Icons]
Name: "{{group}}\\{{#MyAppName}}"; Filename: "{{app}}\\{{#MyAppExeName}}"
Name: "{{group}}\\{{cm:UninstallProgram,{{#MyAppName}}}}"; Filename: "{{uninstallexe}}"
Name: "{{autodesktop}}\\{{#MyAppName}}"; Filename: "{{app}}\\{{#MyAppExeName}}"; Tasks: desktopicon

[Run]
Filename: "{{app}}\\{{#MyAppExeName}}"; Description: "{{cm:LaunchProgram,{{#StringChange(MyAppName, '&', '&&')}}}}"; Flags: nowait postinstall skipifsilent
"""

    installer_dir = project_root / 'scripts' / 'installer'
    installer_dir.mkdir(exist_ok=True)

    script_path = installer_dir / 'installer.iss'
    with open(script_path, 'w') as f:
        f.write(installer_script)

    print(f"  Created {script_path}")
    return script_path


def create_portable_package():
    """Create portable ZIP package"""
    print("\nCreating portable package...")

    dist_dir = project_root / 'dist'
    portable_dir = dist_dir / 'AISignLanguageTranslator_Portable'

    if portable_dir.exists():
        shutil.rmtree(portable_dir)

    portable_dir.mkdir(parents=True)

    # Copy executable
    exe_file = dist_dir / 'AISignLanguageTranslator.exe'
    if exe_file.exists():
        shutil.copy2(exe_file, portable_dir)
        print(f"  Copied {exe_file.name}")

    # Copy documentation
    for doc in ['README.md', 'LICENSE']:
        doc_file = project_root / doc
        if doc_file.exists():
            shutil.copy2(doc_file, portable_dir)
            print(f"  Copied {doc}")

    # Create ZIP
    archive_name = 'AISignLanguageTranslator_Portable_v1.0.0'
    shutil.make_archive(
        str(dist_dir / archive_name),
        'zip',
        portable_dir
    )

    print(f"  Created {archive_name}.zip")


def print_summary():
    """Print build summary"""
    print("\n" + "=" * 60)
    print("BUILD SUMMARY")
    print("=" * 60)

    dist_dir = project_root / 'dist'
    exe_file = dist_dir / 'AISignLanguageTranslator.exe'

    if exe_file.exists():
        size_mb = exe_file.stat().st_size / (1024 * 1024)
        print(f"✓ Executable: {exe_file}")
        print(f"  Size: {size_mb:.2f} MB")

    zip_file = dist_dir / 'AISignLanguageTranslator_Portable_v1.0.0.zip'
    if zip_file.exists():
        size_mb = zip_file.stat().st_size / (1024 * 1024)
        print(f"✓ Portable Package: {zip_file}")
        print(f"  Size: {size_mb:.2f} MB")

    installer_script = project_root / 'scripts' / 'installer' / 'installer.iss'
    if installer_script.exists():
        print(f"✓ Installer Script: {installer_script}")
        print("  Run with Inno Setup to create installer")

    print("=" * 60)


def main():
    """Main build process"""
    print("AI Sign Language Translator - Windows Build Script")
    print("=" * 60)

    # Check if running on Windows
    if sys.platform != 'win32':
        print("WARNING: This script is designed for Windows")

    # Clean previous builds
    clean_build_dirs()

    # Build executable
    if not build_executable():
        sys.exit(1)

    # Create installer script
    create_installer_script()

    # Create portable package
    create_portable_package()

    # Print summary
    print_summary()

    print("\nBuild process completed successfully!")


if __name__ == '__main__':
    main()
