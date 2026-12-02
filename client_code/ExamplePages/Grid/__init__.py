# App Features example: tables
# Run the app and click on the Grid tab to test out this example
from ._anvil_designer import GridTemplate
from anvil import *
from routing import router
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Grid(GridTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)
        # Display dummy data on the Data Grid. 
        # self.rows is the RepeatingPanel inside the DataGrid. 
        # Set its items property to a list of dictionaries or a list of Data Table rows to display data.
        self.rows.items = [{"month": "Jan", "sales": 12}, {"month": "Feb", "sales": 19}, {"month": "Mar", "sales": 15}]
