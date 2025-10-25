from playwright.sync_api import sync_playwright
import time
import textwrap
import pyperclip
import argparse

def submit_to_leetcode(problem_slug, solution_code, language="Python"):
    solution_code = textwrap.dedent(solution_code).strip()
    pyperclip.copy(solution_code)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Set headless=True for invisible browser runs
        context = browser.new_context(
            storage_state="leetcode_state.json",
        )
        page = context.new_page()

        # Go to problem page
        url = f"https://leetcode.com/problems/{problem_slug}/"
        print(f"Opening {url}")
        page.goto(url)
        page.wait_for_selector(".monaco-editor")

        # Select Python language
        print("Selecting Python as the language...")
        try:
            print("Selecting Python3 as the language...")

            page.click("button:has-text('C++')")
            # Wait for the 'Python' option to appear
            page.wait_for_selector("div.text-text-primary:has-text('Python3')")

            # Click on 'Python'
            page.click("div.text-text-primary:has-text('Python3')")

            time.sleep(2)
        except Exception as e:
            print(f"Could not select Python language: {e}")


        print('Waiting for 2 sec')
        time.sleep(2)

        # Replace code in editor
        print("Replacing code in editor...")
        page.click(".monaco-editor")
        page.keyboard.press("Control+A")
        page.keyboard.press("Backspace")
        pyperclip.copy(solution_code)
        page.keyboard.press("Control+V")

        # Click Submit
        print("Submitting solution...")
        submit_btn = page.locator("button:has-text('Submit')")
        submit_btn.click()

        # Wait and fetch verdict
        print("Waiting for verdict...")
        try:
            page.wait_for_selector(".submission-feedback__1JzA", timeout=60000)
            verdict_element = page.locator(".submission-feedback__1JzA")
            verdict = verdict_element.inner_text()
            print("Verdict:", verdict)
        except Exception as e:
            print(f"Could not fetch verdict within timeout: {e}")

        browser.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Submit solution to LeetCode.")
    parser.add_argument("--slug", type=str, required=True, help="Problem slug (e.g., two-sum)")
    parser.add_argument("--solution_file", type=str, required=True, help="Path to solution file")

    args = parser.parse_args()

    with open(args.solution_file, "r") as file:
        solution_code = file.read()

    submit_to_leetcode(args.slug, solution_code, "Python")
