# App Features example: home
# Set this Form as startup and Run to explore the feature pages.
# With Routing activated, keep the generated Routing module as startup instead.
from ._anvil_designer import HomeTemplate
import anvil
from routing import router
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Home(HomeTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)

    @anvil.handle("linear_panel_1", "show")
    def linear_panel_1_show(self, **event_args):
      """This method is called when the linear panel is shown on the screen"""
      pass  # Write Code Here

    @anvil.handle("text_box_1", "pressed_enter")
    def text_box_1_pressed_enter(self, **event_args):
      """This method is called when the user presses Enter in this text box"""
      pass  