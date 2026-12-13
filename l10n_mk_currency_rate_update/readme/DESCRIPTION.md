This module adds the National Bank of the Republic of North Macedonia
(NBRM) as a provider for *Currency Rate Update*. It imports the middle
exchange rates of the NBRM exchange rate list (Курсна листа).

NBRM publishes a list for every calendar day, formed on the previous
working day. Odoo applies a rate from the day after its date, so each
list is stored one day early: the list for 9 November is stored on 8
November, and Odoo uses it on 9 November.

Updating the rates up to a date therefore fetches the list for the
next day. NBRM publishes it in the afternoon; until then the update
finds nothing new and leaves the rates as they are.
