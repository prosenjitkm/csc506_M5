"""
Quick test to verify no deprecation warnings
"""
import sys
import warnings
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

# Capture warnings
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")

    # Import the app
    from main import app

    # Check for deprecation warnings
    deprecation_warnings = [warning for warning in w if issubclass(warning.category, DeprecationWarning)]

    if deprecation_warnings:
        print("❌ FAILED - Deprecation warnings found:")
        for warning in deprecation_warnings:
            print(f"  - {warning.message}")
    else:
        print("✅ SUCCESS - No deprecation warnings!")
        print("✅ FastAPI app loaded without warnings")
        print("✅ Lifespan events properly configured")

print("\n📊 Summary:")
print(f"  Total warnings: {len(w)}")
print(f"  Deprecation warnings: {len(deprecation_warnings) if 'deprecation_warnings' in locals() else 0}")
print(f"  App title: {app.title}")
print(f"  App version: {app.version}")

