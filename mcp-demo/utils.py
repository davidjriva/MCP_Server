import requests
from typing import Optional
from config import BASE_URL, HEADERS
from MCP_types import AppointmentsResponse

def press_next_button(step: str) -> None:
    """
    Logs the next step in the appointment workflow by sending a POST request 
    to the website.

    Args:
        step (str): The name of the workflow step to log.
    
    Returns:
        None
    """
    url = f"{BASE_URL}/appointments/logActivitySWA"
    requests.post(url, headers={**HEADERS, "content-type": "application/json"}, json={"step": step})

def get_vehicle_info(make: str, model: str, year: str) -> dict:
    """
    Retrieves detailed vehicle information and maintenance proposals from the MCP server.

    Args:
        make (str): Vehicle manufacturer (e.g., "Toyota").
        model (str): Vehicle model (e.g., "Camry").
        year (str): Vehicle year (e.g., "2022").

    Returns:
        dict: JSON response containing maintenance proposals and vehicle details.

    Raises:
        requests.HTTPError: If the GET request fails.
    """
    url = f"{BASE_URL}/service/maintenances/proposalsV2"
    params = {
        "maintenanceTypes": "RECOMMENDED,SERVICE,REPAIR,PROMOTION",
        "isGetMaintenanceTypes": "true",
        "vehicle[make]": make,
        "vehicle[model]": model,
        "vehicle[year]": year,
        "vehicle[fuelType]": "HYBRID",
        "vehicle[cylinders]": "4",
        "vehicle[modelCode]": "FE4F8SKN"
    }
    response = requests.get(url, headers=HEADERS, params=params)
    response.raise_for_status()
    return response.json()

def get_all_appointments(transport_mode: str, date_from: str) -> Optional[AppointmentsResponse]:
    """
    Retrieves all available appointments for a given transport mode starting from a specific date.

    Args:
        transport_mode (str): Mode of transport (e.g., "CAR").
        date_from (str): Start date for appointment availability in ISO format (YYYY-MM-DD).

    Returns:
        Optional[AppointmentsResponse]: A JSON object containing appointment data if the request succeeds, otherwise None.
    """
    url = f"{BASE_URL}/appointments/advisorAvailabilities"
    params = {"advisorKey": "RDVWEB", "transportMode": transport_mode, "estimatedTime": "0.50", "dateFrom": date_from}
    response = requests.get(url, headers=HEADERS, params=params)
    if response.status_code == 200:
        return response.json()
    return None

def get_available_time_frames(data: AppointmentsResponse) -> list[str]:
    """
    Extracts all available time frames from the appointment response data.

    Args:
        data (AppointmentsResponse): JSON object containing appointment availability data.

    Returns:
        list[str]: List of available time slots in the format 'YYYY-MM-DDTHH:MM'.
    """
    return [
        f"{day['date']}T{tf['time']}"
        for day in data['days']
        for tf in day['timeFrames']
        if tf['isAvailable']
    ]