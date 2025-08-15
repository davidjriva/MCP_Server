# server.py
from mcp.server.fastmcp import FastMCP
from datetime import date, timedelta
from typing import List
from utils import press_next_button, get_vehicle_info, get_all_appointments, get_available_time_frames

mcp = FastMCP("Demo")

@mcp.tool()
def get_availabilities(
    make: str,
    model: str,
    year: str,
    service: str,
    transportationType: str,
    numWeeksToCheckInAdvance: int
) -> List[str]:
    """Return a list of available calendar time frames for the requested service."""

    press_next_button("NEWCUSTOMERCLICKED")
    vehicle_data = get_vehicle_info(make, model, year)
    press_next_button("VEHICLESTEPDISPLAYED")

    # ... here is where I could use the vehicle data to determine services available,
    # the agent could select a service, and then press service steps
    press_next_button("SERVICESSTEPDISPLAYED")
    
    # ... here is where I would modify the request based on the dealer key and vehicle code
    all_availabilities: List[str] = []

    # Iterate over the requested number of weeks to collect all available appointments
    for week_offset in range(numWeeksToCheckInAdvance):
        date_from = (date.today() + timedelta(weeks=week_offset)).strftime("%Y-%m-%d")
        appointments = get_all_appointments(transportationType, date_from)
        if appointments:
            all_availabilities.extend(get_available_time_frames(appointments))

    return all_availabilities
