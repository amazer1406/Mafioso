from ._anvil_designer import RowTemplate
from routing import router
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Row(RowTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)
