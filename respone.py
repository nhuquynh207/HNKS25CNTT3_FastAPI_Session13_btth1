from datetime import datetime

def response(status_code, message, error, data, path):
    return {
        "status_code": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now().isoformat() + "Z"
    }