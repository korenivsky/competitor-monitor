"""
Скрипт сборки desktop-приложения (Windows .exe / macOS .app + .dmg)
"""
import os
import sys
import subprocess
import shutil
from pathlib import Path


APP_NAME = "CompetitorMonitor"


def build():
    print("=" * 60)
    print("🔨 СБОРКА DESKTOP ПРИЛОЖЕНИЯ")
    print(f"   Платформа: {sys.platform}")
    print("=" * 60)

    current_dir = Path(__file__).parent

    print("\n📦 Проверка PyInstaller...")
    try:
        import PyInstaller
        print(f"   ✓ PyInstaller {PyInstaller.__version__}")
    except ImportError:
        print("   ✗ PyInstaller не установлен. Запустите: pip install pyinstaller")
        sys.exit(1)

    sep = os.pathsep

    args = [
        "pyinstaller",
        "--name", APP_NAME,
        "--onefile" if sys.platform == "win32" else "--windowed",
        "--noconfirm",
        "--clean",
        "--add-data", f"styles.py{sep}.",
        "--add-data", f"api_client.py{sep}.",
        "--hidden-import", "PyQt6",
        "--hidden-import", "PyQt6.QtCore",
        "--hidden-import", "PyQt6.QtWidgets",
        "--hidden-import", "PyQt6.QtGui",
        "--hidden-import", "requests",
        "main.py",
    ]

    print(f"\n🚀 Запуск PyInstaller...")
    print("-" * 60)

    result = subprocess.run(args, cwd=current_dir)

    if result.returncode != 0:
        print("\n❌ Ошибка сборки PyInstaller")
        sys.exit(1)

    dist_dir = current_dir / "dist"

    if sys.platform == "win32":
        _report_exe(dist_dir)
    elif sys.platform == "darwin":
        _report_app(dist_dir)
        _build_dmg(dist_dir, current_dir)
    else:
        print(f"\n✅ Собрано в: {dist_dir / APP_NAME}")


def _report_exe(dist_dir: Path):
    exe = dist_dir / f"{APP_NAME}.exe"
    if exe.exists():
        size_mb = exe.stat().st_size / (1024 * 1024)
        print("\n" + "=" * 60)
        print("✅ СБОРКА .exe ЗАВЕРШЕНА")
        print(f"   Файл:  {exe}")
        print(f"   Размер: {size_mb:.1f} MB")
    else:
        print("\n❌ .exe файл не найден")


def _report_app(dist_dir: Path):
    app = dist_dir / f"{APP_NAME}.app"
    if app.exists():
        print("\n✅ .app бандл создан:")
        print(f"   {app}")
    else:
        print("\n❌ .app бандл не найден")
        sys.exit(1)


def _build_dmg(dist_dir: Path, current_dir: Path):
    app = dist_dir / f"{APP_NAME}.app"
    dmg = dist_dir / f"{APP_NAME}.dmg"

    print("\n📀 Создание .dmg через hdiutil...")

    # Временная папка-staging для содержимого dmg
    staging = dist_dir / "dmg_staging"
    if staging.exists():
        shutil.rmtree(staging)
    staging.mkdir()

    shutil.copytree(app, staging / f"{APP_NAME}.app")

    result = subprocess.run([
        "hdiutil", "create",
        "-volname", APP_NAME,
        "-srcfolder", str(staging),
        "-ov",
        "-format", "UDZO",
        str(dmg),
    ])

    shutil.rmtree(staging)

    if result.returncode == 0 and dmg.exists():
        size_mb = dmg.stat().st_size / (1024 * 1024)
        print("\n" + "=" * 60)
        print("✅ СБОРКА .dmg ЗАВЕРШЕНА")
        print(f"   Файл:   {dmg}")
        print(f"   Размер: {size_mb:.1f} MB")
        print("\n💡 Установка:")
        print(f"   1. Запустите backend: python run.py")
        print(f"   2. Откройте {APP_NAME}.dmg и перетащите приложение в /Applications")
    else:
        print("\n❌ Ошибка создания .dmg")


def clean():
    current_dir = Path(__file__).parent
    print("🧹 Очистка артефактов сборки...")
    for name in ["build", "dist", "__pycache__"]:
        path = current_dir / name
        if path.exists():
            shutil.rmtree(path)
            print(f"   Удалено: {name}/")
    for spec in current_dir.glob("*.spec"):
        spec.unlink()
        print(f"   Удалено: {spec.name}")
    print("✓ Готово")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "clean":
        clean()
    else:
        build()
