
from shiny import ui, App, render, req, reactive
import random


## user interface
header = ui.tags.header(
    ui.card(
        ui.card_header(ui.h1('💰 Expense Tracker')),
        ui.card_body(ui.h5('Personal Finance Management')),
        style="""
        background-color: #14263D;
        color: white;
        padding: 20px;
        border-radius: 12px;
        margin-top: 10px;
        """
    )
)
input_dic = {
    'monthly_income': 'Monthly Income',
    'rent': 'Rent',
    'food': 'Food',
    'transportation': 'Transportation',
    'other_expenses':'Other Expenses'
}
input_objects = []
for username, title in input_dic.items():
    random_number = random.randint(30, 2000)
    new_input = ui.input_numeric(username, title, value=random_number, min=0)
    input_objects.append(new_input)

siderbar_that_has_inputs = ui.sidebar(
    *input_objects,
    title='Monthly Inputs',
    bg='darkgray',
    fg='black',
    width='280px',
    open='desktop'
)

cards = []
expenses_dict = {
    'Rent': 'rent_output_label',
    'Food': 'food_output_label',
    'Transportation': 'transportation_output_label',
    'Other Expenses': 'other_expenses_output_label'
}
for title, username in expenses_dict.items():
    new_card = ui.card(
        ui.card_header(ui.strong(title)),
        ui.card_body(ui.output_text(username)),
        style="""
        margin: 5px;
        padding: 5px;
        """
    )
    cards.append(new_card)


expense_breakdown_card = ui.card(
    ui.card_header(ui.h6('💸 Expense Breakdown')),
    ui.card_body(
        ui.layout_columns(
        *cards,
        style="""
        background-color: lightblue;
        """,
        col_widths=(6,6,6,6)
        )
    )
)


saving_rate_card = ui.card(
    ui.card_header(ui.h6('Saving Rate')),
    ui.card_body(ui.output_text('saving_rate')),
    style="""
    background-color: lightgray;
    margin: 10px;
    padding: 10px;
    """
)
finantial_status_card = ui.card(
    ui.card_header(ui.h6('Financial Status')),
    ui.card_body(ui.output_ui('financial_status')),
    style="""
    background-color: lightgray;
    margin: 10px;
    padding: 10px;
    """
)

overview_dict = {
    'Income': 'income_label_overview',
    'Expenses': 'expenses_label_overview',
    'Remaining': 'remaining_label_overview'
}
overview_cards = []
for title, label_username in overview_dict.items():
    new_card = ui.card(
        ui.card_header(ui.strong(title)),
        ui.card_body(ui.output_text(label_username))
    )
    overview_cards.append(new_card)


overview_card = ui.card(
    ui.card_header(ui.h6('Overview')),
    ui.card_body(
        ui.layout_columns(
        *overview_cards,
        col_widths=(4,4,4)
        )
    )
)

content = ui.layout_sidebar(
    siderbar_that_has_inputs,
    ui.layout_columns(
        overview_card,
        expense_breakdown_card,
        ui.layout_columns(
            saving_rate_card,
            finantial_status_card,
            col_widths=(12, 12)
        ),
        col_widths=(12, 8, 4)
    )
)

footer = ui.tags.footer(
    ui.card(
        ui.p('Expense Tracker V3.0 | Powered by Shiny 🐍'),
        style="""
        background-color: #14263D;
        color: white;
        padding: 6px;
        margin-bottom: 10px;
        border-radius: 12px;
        text-align: center;
        """
    )
)



app_ui = ui.page_fluid(
    header,
    content,
    footer
)


## logic
def server(input, output, session):
    @reactive.calc
    def calculate_total_expenses():
        return input.rent()+ input.food()+ input.transportation()+ input.other_expenses()
    @reactive.calc
    def calculate_remaining():
        return input.monthly_income() - calculate_total_expenses()
    @reactive.calc
    def calculate_saving_rate():
        req(input.monthly_income() is not 0)
        return ((input.monthly_income() - calculate_total_expenses()) / input.monthly_income()) * 100
    @render.ui
    def financial_status():
        if calculate_remaining() > 0:
            return ui.p(f'🟢 Surplus: {calculate_remaining()}', style='color: green;')
        elif calculate_remaining() == 0:
            return ui.p('🟢🔴 Yer 2 Yer', style='color: orange;')
        return ui.p(f'🔴 Deficit: {calculate_remaining()}', style='color: red;')
    @render.text
    def income_label_overview():
        return input.monthly_income()
    @render.text
    def expenses_label_overview():
        return calculate_total_expenses()
    @render.text
    def remaining_label_overview():
        return calculate_remaining()
    @render.text
    def saving_rate():
        return f"{calculate_saving_rate():.2f}%"
    @render.text
    def rent_output_label():
        return input.rent()
    @render.text
    def food_output_label():
        return input.food()
    @render.text
    def transportation_output_label():
        return input.transportation()
    @render.text
    def other_expenses_output_label():
        return input.other_expenses()



## app object
app = App(app_ui, server)