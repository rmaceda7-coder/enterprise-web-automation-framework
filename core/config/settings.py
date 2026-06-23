from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from core.browser.browser_types import BrowserType
from core.config.environments import Environment


class BrowserSettings(BaseModel):
    model_config = SettingsConfigDict(frozen=True)

    type: BrowserType
    headless: bool
    slow_mo: int
    viewport_width: int
    viewport_height: int


class ExecutionSettings(BaseModel):
    model_config = SettingsConfigDict(frozen=True)

    environment: Environment
    base_url: str
    timeout: int


class ArtifactSettings(BaseModel):
    model_config = SettingsConfigDict(frozen=True)

    screenshot_on_failure: bool
    video_on_failure: bool
    trace_on_failure: bool


class LocalizationSettings(BaseModel):
    model_config = SettingsConfigDict(frozen=True)

    locale: str


class EnvironmentVariables(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        frozen=True,
        extra="ignore",
    )

    env: Environment = Field(default=Environment.DEV, alias="ENV")
    browser: BrowserType = Field(default=BrowserType.CHROMIUM, alias="BROWSER")
    headless: bool = Field(default=True, alias="HEADLESS")
    base_url: str = Field(default="https://www.google.com", alias="BASE_URL")
    timeout: int = Field(default=30000, alias="TIMEOUT")
    slow_mo: int = Field(default=0, alias="SLOW_MO")
    screenshot_on_failure: bool = Field(default=True, alias="SCREENSHOT_ON_FAILURE")
    video_on_failure: bool = Field(default=True, alias="VIDEO_ON_FAILURE")
    trace_on_failure: bool = Field(default=True, alias="TRACE_ON_FAILURE")
    locale: str = Field(default="en-US", alias="LOCALE")
    viewport_width: int = Field(default=1920, alias="VIEWPORT_WIDTH")
    viewport_height: int = Field(default=1080, alias="VIEWPORT_HEIGHT")


class Settings(BaseModel):
    model_config = SettingsConfigDict(frozen=True)

    browser: BrowserSettings
    execution: ExecutionSettings
    artifacts: ArtifactSettings
    localization: LocalizationSettings

    @classmethod
    def load(cls) -> "Settings":
        env_vars = EnvironmentVariables()

        return cls(
            browser=BrowserSettings(
                type=env_vars.browser,
                headless=env_vars.headless,
                slow_mo=env_vars.slow_mo,
                viewport_width=env_vars.viewport_width,
                viewport_height=env_vars.viewport_height,
            ),
            execution=ExecutionSettings(
                environment=env_vars.env,
                base_url=env_vars.base_url,
                timeout=env_vars.timeout,
            ),
            artifacts=ArtifactSettings(
                screenshot_on_failure=env_vars.screenshot_on_failure,
                video_on_failure=env_vars.video_on_failure,
                trace_on_failure=env_vars.trace_on_failure,
            ),
            localization=LocalizationSettings(
                locale=env_vars.locale,
            ),
        )


settings = Settings.load()