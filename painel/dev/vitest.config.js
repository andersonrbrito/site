import { defineConfig } from "vitest/config";
export default defineConfig({ test: { environment: "node", include: ["tests/**/*.test.{js,ts}"], exclude: ["**/node_modules/**", "**/._*"], testTimeout: 60000, hookTimeout: 120000 } });
