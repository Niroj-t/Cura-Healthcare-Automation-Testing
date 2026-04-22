class Config:
    # Application URL
    BASE_URL = "https://katalon-demo-cura.herokuapp.com/"

    # Browser configuration
    BROWSER = "chrome"
    IMPLICIT_WAIT = 5
    EXPLICIT_WAIT = 10

    # Test credentials (demo)
    USERNAME = "John Doe"
    PASSWORD = "ThisIsNotAPassword"

    # Test data
    FACILITY = "Hongkong CURA Healthcare Center"
    VISIT_DATE = "20/03/2026"
    COMMENT = "Automation test appointment"

    # Execution settings
    HEADLESS = False
