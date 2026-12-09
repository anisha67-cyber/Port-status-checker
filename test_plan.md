
# Port Checker – Test Plan

## Objective

To test whether the Port Checker program correctly identifies open and closed TCP ports and handles invalid inputs.

## Test 1 – Open Port

1. Start a local web server on port 8000.
2. Run the Port Checker.
3. Enter hostname: localhost
4. Enter port: 8000

Expected Result:
Port 8000 should be reported as OPEN.

## Test 2 – Closed Port

1. Stop the local web server.
2. Run the Port Checker again.
3. Enter hostname: localhost
4. Enter port: 8000

Expected Result:
Port 8000 should be reported as CLOSED.

## Test 3 – Invalid Hostname

1. Run the Port Checker.
2. Enter an invalid hostname.

Expected Result:
The program should display an appropriate error message.

## Test 4 – Invalid Port

1. Enter a port number outside the valid range (0–65535).

Expected Result:
The program should reject the invalid port.

## Test 5 – Port Range

1. Enter a valid hostname.
2. Enter a small port range.

Expected Result:
The program should check each port in the range and display its status.

## Test 6 – Maximum Port Range

The program should not accept a range containing more than 100 ports.

## Conclusion

The Port Checker should correctly identify port status, handle invalid input and complete the tests without unexpected errors.
