# Mock REST API for Render

A simple Flask-based mock REST API with two endpoints, ready for deployment on Render.

# GAW Mock REST API for Render

A Flask-based mock REST API with configurable response codes and delays, ready for deployment on Render.

## Endpoints

### 1. Daily Mock Endpoint
**Pattern**: `/gaw-daily-mock/{status_code_response}/{response_delay}/{*restOfPath}`

- **status_code_response**: HTTP status code(s) to return
  - Single code: `200`, `404`, `500`
  - Range: `200-201-404` (randomly selects one)
- **response_delay**: Delay in seconds before responding
  - Single delay: `0`, `2`, `5`
  - Range: `1-5` (randomly selects between 1 and 5 seconds)
- **restOfPath**: Any additional path (optional)
- **Supports all HTTP methods**: GET, POST, PUT, DELETE, PATCH

**Examples**:
- `GET /gaw-daily-mock/200/0/` - Returns 200 with no delay
- `POST /gaw-daily-mock/200-201-400/2-5/users` - Random status from [200,201,400], random delay 2-5s
- `GET /gaw-daily-mock/404/1/invalid/path` - Returns 404 with 1-second delay

### 2. Monthly Mock Endpoint
**Pattern**: `/gaw-monthly-mock/{status_code_response}/{response_delay}/{*restOfPath}`

- **status_code_response**: HTTP status code(s) to return
  - Single code: `200`, `404`, `500`
  - Range: `200-201-404` (randomly selects one)
- **response_delay**: Delay in seconds before responding
  - Single delay: `0`, `2`, `5`
  - Range: `1-5` (randomly selects between 1 and 5 seconds)
- **restOfPath**: Any additional path (optional)
- **Supports all HTTP methods**: GET, POST, PUT, DELETE, PATCH

**Examples**:
- `GET /gaw-monthly-mock/200/0/` - Returns 200 with no delay
- `PUT /gaw-monthly-mock/500-502-503/3-10/api/data` - Random error status, random delay 3-10s
- `DELETE /gaw-monthly-mock/204/0/resource/123` - Returns 204 with no delay

### 3. Health Check (`/`)
- **GET**: Returns API status and available endpoints

## Response Structure

Each endpoint returns JSON with the exact structure from your Azure Function:
```json
{
  "timestamp": "2025-10-20T10:30:00-05:00",
  "method": "GET",
  "url": "http://localhost:5000/gaw-daily-mock/200-404/1-3/api/test",
  "path_parameters": {
    "status_code_response": "200-404",
    "selected_status_code": "200",
    "response_delay": "1-3",
    "selected_delay": 2
  }
}
```

**Key Features**:
- UTC-5 timezone for timestamps
- Random selection from status code ranges
- Random selection from delay ranges
- Complete request details in response
- Logging of all requests and responses

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## Example Requests

### Daily Mock Examples
```bash
# Basic successful request
curl http://localhost:5000/gaw-daily-mock/200/0/

# Random status code selection with delay range
curl http://localhost:5000/gaw-daily-mock/200-201-400/2-5/api/analytics/daily

# Multiple error codes with variable delay
curl http://localhost:5000/gaw-daily-mock/500-502-503/1-10/

# POST request with status code range
curl -X POST http://localhost:5000/gaw-daily-mock/201-400/0/data \
  -H "Content-Type: application/json" \
  -d '{"metric": "visits", "value": 1500}'
```

### Monthly Mock Examples
```bash
# Basic successful request
curl http://localhost:5000/gaw-monthly-mock/200/0/

# Random delay with fixed status code
curl http://localhost:5000/gaw-monthly-mock/200/1-5/reports

# Simulate various error scenarios
curl http://localhost:5000/gaw-monthly-mock/401-403-500/2-8/secure/data

# PUT request with ranges
curl -X PUT http://localhost:5000/gaw-monthly-mock/200-204/0-2/update \
  -H "Content-Type: application/json" \
  -d '{"month": "October", "visits": 38500}'
```

### Understanding the Response
Each call will show different selected values due to randomization:
```bash
# This call might return status 404 with 3-second delay
curl http://localhost:5000/gaw-daily-mock/200-404-500/1-5/test

# Same call might return status 200 with 1-second delay
curl http://localhost:5000/gaw-daily-mock/200-404-500/1-5/test
```

## Deployment on Render

1. **Create a new account** on [Render](https://render.com) if you don't have one

2. **Push your code to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Flask mock REST API"
   # Create a repository on GitHub and push your code
   ```

3. **Deploy on Render**:
   - Go to your Render dashboard
   - Click "New +" and select "Web Service"
   - Connect your GitHub repository
   - Configure the service:
     - **Name**: `your-mock-api`
     - **Environment**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
     - **Plan**: Select "Free" for testing

4. **Deploy**: Click "Create Web Service"

Render will automatically deploy your API and provide you with a URL like `https://your-mock-api.onrender.com`

## Environment Variables

No environment variables are required for basic functionality. The app will use PORT from Render automatically.

## Features

- ✅ **Exact Azure Function Logic**: Implements the same randomization and response structure
- ✅ **Status Code Ranges**: Support for single codes or ranges (e.g., `200-201-404`)
- ✅ **Delay Ranges**: Support for single delays or ranges (e.g., `1-5` seconds)
- ✅ **Random Selection**: Randomly selects from provided ranges on each request
- ✅ **UTC-5 Timezone**: Timestamps in UTC-5 timezone as per original
- ✅ **All HTTP Methods**: GET, POST, PUT, DELETE, PATCH supported
- ✅ **Request Logging**: Detailed logging of requests and responses
- ✅ **Path Parameters**: Complete path parameter details in response
- ✅ **Ready for Render**: Zero-config deployment to Render
- ✅ **Health Check**: Root endpoint for monitoring