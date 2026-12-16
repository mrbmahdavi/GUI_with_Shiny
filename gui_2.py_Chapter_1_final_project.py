from shiny import App, ui, render, reactive, req
import json

## User Interface
app_ui = ui.page_fluid(
    ui.h1('Smart Expense Calculator 💰'),
    ui.output_text('header_label'),

    ui.hr(),
    ui.h3('Expense Information'),
    ui.input_text('name', 'Expense name: '),
    ui.input_text('category', 'Category: '),
    ui.input_numeric('price', 'Price per item (€): ',
                     value=0, min=0, step=0.1),
    ui.input_numeric('quantity', 'Quantity: ',
                     min=0, value=0, step=1),
    ui.input_slider('discount', 'Discount: ',
                    min=0, max=100, step=1,value=10),
    ui.input_numeric('available_budget', 'Available budget (€):',
                     min=0, value=100),
    ui.hr(),
    ui.h3('Live Expense Overview'),
    ui.output_text('subtotal_label'),
    ui.output_text('discount_amount_label'),
    ui.output_text('final_price_label'),
    ui.output_text('remaining_budget_label'),
    ui.output_ui('status'),

    ui.hr(),
    ui.input_action_button('generate', 'Generate Report'),
    ui.output_code('final_expense_report'),
    ui.output_text('number_of_clicks_label'),

    ui.hr(),
    ui.output_text('footer_label')
)


## Logic
def server(input, output, session):
    @render.text
    def header_label():
        return "Expense Tracker | Shiny Edition V1.0"
    @reactive.calc
    def calculate_subtotal():
        price = input.price()
        amount = input.quantity()

        req(price is not None, amount is not None)
        return price * amount
    @reactive.calc
    def discount_amount():
        discount = (input.discount())/100
        req(discount is not None)
        return calculate_subtotal()*discount
    @reactive.calc
    def calculate_remaining_budget():
        available_budget = input.available_budget()
        req(available_budget is not None)
        return available_budget - (calculate_subtotal()-discount_amount())

    @render.text
    def subtotal_label():
        return f"Subtotal: €{calculate_subtotal():.2f}"
    @render.text
    def discount_amount_label():
        return f"Discount amount: €{discount_amount():.2f}"
    @render.text
    def final_price_label():
        return f"Final price: €{calculate_subtotal() - discount_amount()}"
    @render.text
    def remaining_budget_label():
        return f"Remaining Budget: €{calculate_remaining_budget():.2f}"
    @render.ui
    def status():
        if calculate_remaining_budget() > 0:
            return ui.h5('✓ Within Budget', style='color: green;')
        elif calculate_remaining_budget() < 0:
            return ui.h5('✗ Budget Exceeded', style='color: red;')
        else:
            return ui.h5('✓ Just on budget! yer be yer!', style='color: green;')
    @render.text
    @reactive.event(input.generate)
    def final_expense_report():
        req(input.name() is not None, input.category() is not None, input.price() is not None,
            input.quantity() is not None, input.available_budget() is not None)
        status_for_dictionary = 'Whithin budget' if calculate_remaining_budget() >= 0 else 'Budget Exceeded'
        final_dictionary = {
            'Expense': input.name(),
            'Category': input.category(),
            'price_per_item': input.price(),
            'Quantity': input.quantity(),
            'discount_percentage': input.discount(),
            'subtotal': calculate_subtotal(),
            'discount_amount': discount_amount(),
            'final_price': calculate_subtotal() - discount_amount(),
            'budget': input.available_budget(),
            'remaining_budget': calculate_remaining_budget(),
            'status': status_for_dictionary
        }
        return json.dumps(final_dictionary, indent=4)
    @render.text
    @reactive.event(input.generate)
    def number_of_clicks_label():
        return f"Generate button clicks: {input.generate()}"
    @render.text
    def footer_label():
        return "Smart Expense Calculator | Powered by Shiny 🐍"




## App object
app = App(app_ui, server)