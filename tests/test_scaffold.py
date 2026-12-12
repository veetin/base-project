from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_app_package_importable():
    import app

    assert app is not None


def test_expected_folder_structure():
    for rel in (
        "app/api",
        "app/api/dependecies",
        "app/api/routers",
        "app/api/schemas",
        "app/api/services",
        "app/infrastructure/db",
        "config",
        "tests",
    ):
        assert (ROOT / rel).is_dir(), rel
