# ATM PIN Verification System

print("=" * 50)
print("        ATM PIN VERIFICATION SYSTEM")
print("=" * 50)
print("🔒 Please enter your 4-digit PIN to access your account.")
print("⚠️  You have 3 attempts to enter the correct PIN.")
print()

# Predefined correct PIN
correct_pin = "1234"
attempts = 3

# Main verification loop
while attempts > 0:
    print(f"\nAttempts remaining: {attempts}")
    entered_pin = input("Enter your 4-digit PIN: ")
    
    # Validate PIN length
    if len(entered_pin) != 4 or not entered_pin.isdigit():
        print("❌ Invalid PIN! Please enter exactly 4 digits.")
        continue
    
    # Check if PIN is correct
    if entered_pin == correct_pin:
        print("✅ Access Granted! Welcome to your account.")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print("❌ Incorrect PIN! Please try again.")
        else:
            print("❌ Incorrect PIN!")
else:
    # This else clause executes when while loop completes normally (without break)
    print("🚫 Access Denied! You have exceeded the maximum number of attempts.")
    print("💳 Your card has been temporarily blocked. Please contact your bank.")

# Success message if access granted
if attempts > 0:
    print("\n" + "=" * 40)
    print("        ACCOUNT DASHBOARD")
    print("=" * 40)
    print("💰 Balance: $2,500.00")
    print("🏦 Account: **** **** **** 1234")
    print("📊 Last login: Today")
    print("=" * 40)