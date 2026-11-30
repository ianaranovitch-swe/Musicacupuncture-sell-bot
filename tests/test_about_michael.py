"""Тесты портретов About Michael."""

from pathlib import Path

from music_sales.about_michael import (
    ABOUT_MICHAEL_PHOTO_2_REL,
    ABOUT_MICHAEL_PHOTO_REL,
    ABOUT_MICHAEL_VIDEO_REL,
    existing_about_michael_photos,
    existing_about_michael_video,
)


def test_existing_about_michael_video(tmp_path):
    video = tmp_path / ABOUT_MICHAEL_VIDEO_REL
    video.parent.mkdir(parents=True)
    video.write_bytes(b"mp4")
    assert existing_about_michael_video(tmp_path) == video
    assert existing_about_michael_video(tmp_path / "missing") is None


def test_existing_about_michael_photos_finds_both(tmp_path):
    assets = tmp_path / "assets"
    assets.mkdir()
    (assets / "about-michael.png").write_bytes(b"1")
    (assets / "about-michael-2.png").write_bytes(b"2")
    found = existing_about_michael_photos(tmp_path)
    assert [p.name for p in found] == ["about-michael.png", "about-michael-2.png"]


def test_existing_about_michael_photos_skips_missing_second(tmp_path):
    assets = tmp_path / "assets"
    assets.mkdir()
    (assets / "about-michael.png").write_bytes(b"1")
    found = existing_about_michael_photos(tmp_path)
    assert len(found) == 1
    assert found[0] == tmp_path / ABOUT_MICHAEL_PHOTO_REL


def test_repo_has_second_portrait_file():
    root = Path(__file__).resolve().parent.parent
    assert (root / ABOUT_MICHAEL_PHOTO_2_REL).is_file()


def test_website_about_photos_keep_natural_aspect():
    """
    Только website.html (главная витрина), НЕ about.html.

    На главной About-блок использует id/class:
      #about-founder-photo-2, .about-founder-photo
    Отдельная страница about.html использует class="portrait" без этих id —
    её проверяет test_about_html_portrait_keeps_natural_aspect.
    """
    root = Path(__file__).resolve().parent.parent
    website = root / "website.html"
    assert website.is_file(), "website.html must exist — About/Free Track live on the main site"
    html = website.read_text(encoding="utf-8")

    # website.html About Michael: второе фото 800×533 — не квадрат 420×420.
    assert 'id="about-founder-photo-2"' in html
    assert 'width="800" height="533"' in html
    photo_css_start = html.find(".about-founder-photo {")
    assert photo_css_start != -1
    photo_css = html[photo_css_start : photo_css_start + 450]
    assert "height: auto" in photo_css
    assert "object-fit: contain" in photo_css

    # website.html Free Super Feng Shui: явный квадрат (--cover-size).
    free_css_start = html.find(".free-box img.cover-main {")
    assert free_css_start != -1
    free_css = html[free_css_start : free_css_start + 500]
    assert "--cover-size: min(280px, 80vw)" in free_css
    assert "height: var(--cover-size)" in free_css
    assert "object-fit: contain" in free_css


def test_about_html_portrait_keeps_natural_aspect():
    """
    Только about.html (отдельная страница).

    Здесь нет #about-founder-photo-2 — используются <img class="portrait">.
    """
    root = Path(__file__).resolve().parent.parent
    about = root / "about.html"
    assert about.is_file(), "about.html must exist"
    html = about.read_text(encoding="utf-8")
    assert 'id="about-founder-photo-2"' not in html
    assert 'class="portrait"' in html
    assert 'width="800" height="533"' in html
    portrait_css_start = html.find(".portrait {")
    assert portrait_css_start != -1
    portrait_css = html[portrait_css_start : portrait_css_start + 450]
    assert "height: auto" in portrait_css
    assert "object-fit: contain" in portrait_css
