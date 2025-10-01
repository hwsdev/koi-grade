#!/bin/bash
#
# Health check script for monitoring
# Returns 0 if healthy, 1 if unhealthy
#

APP_URL="http://localhost:8501"
SERVICE_NAME="koi-grade"

# Check if service is running
if ! systemctl is-active --quiet $SERVICE_NAME; then
    echo "ERROR: Service is not running"
    exit 1
fi

# Check if port is listening
if ! netstat -tulpn | grep -q ":8501"; then
    echo "ERROR: Port 8501 is not listening"
    exit 1
fi

# Check HTTP response
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" $APP_URL)
if [ "$HTTP_CODE" -ne 200 ]; then
    echo "ERROR: HTTP response code: $HTTP_CODE"
    exit 1
fi

echo "OK: Application is healthy"
exit 0
