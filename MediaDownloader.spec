# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['app.py'],
    pathex=[],
    binaries=[],
    datas=[],
    # lxml (dépendance de python-docx) charge etree/_elementpath dynamiquement, et
    # yt_dlp_ejs (solveur de challenges JS YouTube -- résout "Only images are
    # available") est importé conditionnellement par yt-dlp : l'analyse statique de
    # PyInstaller ne voit aucun des deux, on les déclare donc explicitement.
    hiddenimports=['lxml.etree', 'lxml._elementpath', 'yt_dlp_ejs', 'yt_dlp_ejs.yt'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='MediaDownloader',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
