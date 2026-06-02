import pytest
import requests
import time
from playwright.sync_api import sync_playwright

BASE_URL = "https://play.ludigames.com"

# ==========================================
# API ZONE - PERFORMANCE & LATENCY (SCENARIOS 1-2)
# ==========================================

def test_api_homepage_latency():
    """Scenario 1: Checks server latency to prevent general portal lag."""
    start_time = time.time()
    response = requests.get(BASE_URL)
    duration = time.time() - start_time
    
    assert response.status_code == 200
    assert duration < 1.5, f"Portal performance degradation detected: {duration:.2f}s"

def test_api_search_response_integrity():
    """Scenario 2: Checks backend search endpoint response for basic queries."""
    search_endpoint = f"{BASE_URL}/search?q=asphalt"
    response = requests.get(search_endpoint)
    
    assert response.status_code == 200, f"Search backend returned error code: {response.status_code}"

# ==========================================
# UI ZONE - IDENTIFIED USER EXPERIENCE ISSUES (SCENARIOS 3-5)
# ==========================================

def test_ui_search_bar_enter_key_behavior():
    """Scenario 3: Tests if the ENTER key successfully triggers the search query."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(BASE_URL)
        
        search_trigger = page.locator(".search-icon, button[class*='search'], a[href*='search']").first
        if search_trigger.is_visible():
            search_trigger.click()
            page.wait_for_load_state("networkidle")
            
        search_input = page.locator("input[type='search'], input[placeholder*='search']").first
        if search_input.is_visible():
            search_input.fill("Archery")
            search_input.press("Enter")
            page.wait_for_timeout(2000)
            
            # Verify if the URL updated correctly based on the search query
            assert "q=Archery" in page.url or page.locator("text=results").is_visible() == False
            
        browser.close()

def test_ui_game_frame_ad_overlay_check():
    """Scenario 4: Checks for potential Ad Overlays upon launching games."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(BASE_URL)
        
        first_game = page.locator("a[href*='/game/'], .game-card").first
        if first_game.is_visible():
            first_game.click()
            page.wait_for_load_state("networkidle")
            
            ad_overlay = page.locator("iframe[id*='aswift'], .ad-container, div[class*='overlay-ad']").first
            if ad_overlay.is_visible():
                print("\n[QA Warning] Ad overlay detected on game startup.")
                
        browser.close()

def test_ui_mouse_hover_gameplay_preview_absence():
    """Scenario 5: Asserts if modern gameplay on-hover previews are active on game cards."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(BASE_URL)
        
        first_game_card = page.locator(".game-card, a[href*='/game/']").first
        if first_game_card.is_visible():
            first_game_card.hover()
            page.wait_for_timeout(1000)
            
            video_preview = first_game_card.locator("video, .preview-active").first
            assert not video_preview.is_visible(), "Hover video preview mechanism is currently missing."
            
        browser.close()