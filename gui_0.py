
from shiny import ui, App, render, reactive, req

####################
## User Interface ##
####################

app_ui = ui.page_fluid(
    ui.h1('Expense Calculator 💰'),
    ui.input_numeric('price', 'Price per item (€):',
                     value=0, min=0, step=0.1),
    ui.input_numeric('quantity', 'Quantity:',
                     value=0, min=0, step=1),
    ui.input_slider('discount', 'Discount:',
                    min=0, max=100, value=0, step=1),
    ui.input_action_button('calculate', 'Calculate'),

    ui.hr(),

    ui.output_text('subtotal_label'),
    ui.output_text('discount_label'),
    ui.output_text('final_price_label')
)


###########
## logic ##
###########

def server(input, output, session):

    @reactive.calc
    def subtotal():
        price = input.price()
        quantity = input.quantity()

        req(price is not None, quantity is not None)
        return price * quantity
    @reactive.calc
    def discount_amount():
        req(input.discount() is not None)
        return subtotal() * (input.discount()/100)

    @render.text
    def subtotal_label():
        return f"Subtotal: €{subtotal()}"
    @render.text
    def discount_label():
        discount = (input.discount()/100)*subtotal()
        return f"Discount amount: €{discount_amount():.2f}"
    @render.text
    @reactive.event(input.calculate)
    def final_price_label():
        final_price = subtotal() - discount_amount()
        return f"Final Price: €{final_price:.2f}"

################
## app object ##
################

app = App(app_ui, server)