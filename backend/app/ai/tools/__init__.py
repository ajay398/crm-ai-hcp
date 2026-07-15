from app.ai.tools.hcp_tools import search_hcp
from app.ai.tools.product_tools import search_product

from app.ai.tools.interaction_tools import (
    log_interaction,
    edit_interaction,
    clear_form,
    validate_data,
    submit_interaction,
)

TOOLS = [
    search_hcp,
    search_product,
    log_interaction,
    edit_interaction,
    clear_form,
    validate_data,
    submit_interaction,
]