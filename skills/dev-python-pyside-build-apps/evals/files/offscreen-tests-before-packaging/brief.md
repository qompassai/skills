# Offscreen tests before packaging

This PySide6 app is about to be packaged with pyside6-deploy. Before any packaging run: run the pytest-qt suite headlessly (QT_QPA_PLATFORM=offscreen) over the Qt-free logic and the window's model, fix what it surfaces in the logic modules, and only then produce the deploy artefact and verify its clean-environment launch.
