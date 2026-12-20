
from shiny import ui, App, render, reactive, req
import random


## user interface
header = ui.tags.header(
    ui.card(
        ui.layout_columns(
            ui.card(ui.h1('💰 Expense Tracker'),
                    ui.h5('Personal Finantial Management'),
                    style="""
                    text-align: left;
                    background-color:  #14263D;
                    color: white;
                    """),
            ui.card(
                ui.h3('    '),
                ui.h5('December 2026'),
                    style="""
                    text-align: right;
                    background-color:  #14263D;
                    color: white;
                    """),
        col_widths=(6,6)
    ),
    style="""
    background-color:  #14263D;
    margin-top: 10px;
    padding: 6px;
    border-radius: 10px;
    """
    )
)

#### Sidebar ####
input_siderbar_cards_dict = {
    'Income': 'monthly_income',
    'Rent': 'rent',
    'Food': 'food',
    'Transport': 'transport',
    'Other Expenses': 'other_expenses'
}
sidebar_cards = []
for title, username in input_siderbar_cards_dict.items():
    new_card = ui.card(
        ui.input_numeric(username, title, value=random.randint(50, 2000), min=0),
        style="""
        background-color: lightblue;
        """
    )
    sidebar_cards.append(new_card)
input_siderbar = ui.sidebar(
    ui.card(
        ui.card_header(ui.h4('Monthly Tracker'),style='color: white'),
        ui.card_body(
            *sidebar_cards,
            style="""
            padding: 0px;
            margin:8px;
            """
        ),
        ui.card_footer(
            ui.input_numeric('savings_target', 'Savings Target', min=0, value=300),
            style="""
            background-color: lightblue;
            margin-top: 8px;
            border-radius: 10px;
            """
        ),
        style="""
        background-color: darkblue;
        """
    ),
    width='280px',
    open='open',
    bg='darkblue'
)
overview_cards_row2 = []
overview_cards_row2_dict = {
    'Income': 'overview_income_label',
    'Expenses':'overview_expenses_label',
    'Remaining':'overview_remaining_label'
}
for title, username in overview_cards_row2_dict.items():
    new_card = ui.card(
        ui.h6(title),
        ui.output_ui(username)
    )
    overview_cards_row2.append(new_card)
overview_card = ui.card(
    ui.card_header(
        ui.h4('Monthly Overview',
              style="""
                padding: 5px;
                """)
    ),
    ui.card_body(
        ui.layout_columns(
            *overview_cards_row2,
            col_widths=(4,4,4)
        )
    )
)
expenses_breakdown_cards_list = []
expenses_breakdown_cards_dict = {
    'Rent':'rent_label_eb', # eb at the end for expense breakdown
    'Food':'food_label_eb',
    'Transport':'transport_label_eb',
    'Other Expenses': 'other_expenses_label_eb'
}
for title_1, username_1 in expenses_breakdown_cards_dict.items():
    new_card_1 = ui.card(
        ui.p(title_1),
        ui.output_text(username_1)
    )
    expenses_breakdown_cards_list.append(new_card_1)
expenses_breakdown_card = ui.card(
    ui.h5('Expense Breakdown'),
    ui.layout_columns(
        *expenses_breakdown_cards_list,
        col_widths=(6,6,6,6)
    )
)

saving_rate_card = ui.card(
    ui.h6('Saving Rate'),
    ui.output_ui('saving_rate')
)

financial_status_card = ui.card(
    ui.h6('Financial Status'),
    ui.output_ui('financial_status')
)

saving_target_card = ui.card(
    ui.layout_columns(
        ui.card(
            ui.output_ui('saving_target_card_title'),
            ui.output_ui('below_above_target_label')
        ),
        ui.card(
            ui.output_ui('target_missed_passed')
        ),
        col_widths=(9,3)
    )
)

content = ui.layout_sidebar(
    input_siderbar,
    ui.layout_columns(
        overview_card,
        ui.layout_columns(
            expenses_breakdown_card,
            ui.layout_columns(
                saving_rate_card,
                financial_status_card,
                col_widths=(12, 12)
            ),
            col_widths=(8, 4)
        ),
        saving_target_card,
        col_widths=(12, 12, 12)
    )
)

footer = ui.tags.footer(
    ui.card(
        ui.h6('Expense Tracker V4.0 | Powered by Shiny'),
        style="""
        background-color: #14263D;
        color: white;
        text-align: center;
        margin-bottom: 6px;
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
        req(input.rent() is not None,
            input.food() is not None,
            input.transport() is not None,
            input.other_expenses() is not None)
        return input.rent()+input.food()+input.transport()+input.other_expenses()
    @reactive.calc
    def calculate_remaining():
        return input.monthly_income() - calculate_total_expenses()
    @reactive.calc
    def calculate_saving_rate():
        req(input.monthly_income() != 0)
        return (calculate_remaining()/input.monthly_income())*100
    @reactive.calc
    def calculate_savings_target():
        req(input.savings_target() is not None)
        return calculate_remaining() - input.savings_target()
    @render.text
    def rent_label_eb():
        return input.rent()
    @render.text
    def food_label_eb():
        return input.food()
    @render.text
    def transport_label_eb():
        return input.transport()
    @render.text
    def other_expenses_label_eb():
        return input.other_expenses()
    @render.ui
    def overview_income_label():
        req(input.monthly_income() is not None)
        return ui.h4(f'€ {input.monthly_income():.2f}')
    @render.ui
    def overview_expenses_label():
        return ui.h4(f'€ {calculate_total_expenses():.2f}')
    @render.ui
    def overview_remaining_label():
        if calculate_remaining() > 0:
            return ui.h4(f'€ {calculate_remaining():.2f}', style='color: green; font-weight: bold;')
        elif calculate_remaining() == 0:
            return ui.h4(f'NOTHING LEFT!', style='font-weight: bold;')
        return ui.h4(f'€ {calculate_remaining():.2f}', style='color: red; font-weight: bold;')
    @render.ui
    def saving_rate():
        return ui.h4(f'{calculate_saving_rate():.2f}%', style='font-weight: bold;')
    @render.ui
    def financial_status():
        if calculate_remaining() > 0:
            return ui.h4("Surplus", style='color: green; font-weight: bold;')
        elif calculate_remaining() == 0:
            return ui.h4("Yer 2 Yer", style='color: orange; font-weight: bold')
        return ui.h4("Deficit", style='color: red; font-weight: bold;')
    @render.ui
    def target_missed_passed():
        if calculate_savings_target() > 0:
            return ui.h3('Target met', style='color: green;')
        elif calculate_savings_target() == 0:
            return ui.h3('Bullseye', style='color: orange;')
        return ui.h3('Target missed', style='color: red;')
    @render.ui
    def saving_target_card_title():
        if calculate_savings_target()>0:
            return ui.h5(f'🏦 Savings target €{input.savings_target():.2f}', style='color:green;')
        elif calculate_savings_target() == 0:
            return ui.h5(f'🏦 Savings target €{input.savings_target():.2f}', style='color:orange;')
        return ui.h5(f'🏦 Savings target €{input.savings_target():.2f}', style='color:red;')
    @render.ui
    def below_above_target_label():
        if calculate_savings_target()>0:
            return ui.h4(f'€{calculate_savings_target():.2f} above target', style='color:green;')
        elif calculate_savings_target() == 0:
            return ui.h4(f'€{calculate_savings_target():.2f}', style='color:orange;')
        return ui.h4(f'€{abs(calculate_savings_target()):.2f} below target', style='color:red;')


## app object
app = App(app_ui, server)