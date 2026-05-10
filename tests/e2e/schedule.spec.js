import { test, expect } from '@playwright/test';

test('should allow creating a task and seeing it in the schedule', async ({ page }) => {
  await page.goto('http://localhost:5173');

  // Fill out the task form
  await page.fill('input[placeholder="What needs to be done?"]', 'E2E Test Task');
  await page.fill('input[type="number"]', '45');
  await page.selectOption('select', 'High');

  // Click Add Task
  await page.click('button:has-text("Add Task")');

  // Verify task appears in Active Tasks
  await expect(page.locator('p:has-text("E2E Test Task")').first()).toBeVisible();

  // Verify task appears in Schedule
  await expect(page.locator('h3:has-text("E2E Test Task")').first()).toBeVisible();

  // Verify analytics updated
  await expect(page.locator('text=Productivity Score')).toBeVisible();
});
