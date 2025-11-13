from server_web.app import app
import motors.controller

if __name__ == "__main__":
    try:
        app.run(host='0.0.0.0', port=5000)

        print(
            "If you saw the wheels move forward as expected (left, then right), "
            + "everything is fine"
        )
    except ValueError as v:
        print(f"ERROR: {v}")
        print("Check that motors and encoders are correctly wired")
