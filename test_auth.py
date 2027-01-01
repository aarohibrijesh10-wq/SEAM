
import tempfile
from pathlib import Path

from auth.auth_manager import AuthManager


# Use a temporary database so real user data is untouched.
with tempfile.TemporaryDirectory() as temp_dir:

    AuthManager.DB_PATH = Path(temp_dir) / "test_users.db"

    auth = AuthManager()

    # Test account registration.
    success, message = auth.register_user(
        "seam_test_user",
        "TestPassword123!"
    )
    assert success, message
    print("PASS: Account registration")

    # Test correct password.
    assert auth.authenticate_user(
        "seam_test_user",
        "TestPassword123!"
    )
    print("PASS: Correct password authentication")

    # Test incorrect password.
    assert not auth.authenticate_user(
        "seam_test_user",
        "WrongPassword123!"
    )
    print("PASS: Incorrect password rejected")

    # Test duplicate username.
    success, message = auth.register_user(
        "seam_test_user",
        "AnotherPassword123!"
    )
    assert not success
    print("PASS: Duplicate username rejected")

print("\nAll authentication tests passed!")