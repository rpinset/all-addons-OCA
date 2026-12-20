- Set the *Warehouse* on the WMS backend (see `edi_wms_oca`): the reports
  of its exchanges are compared with the stock of that warehouse.
- With `edi_queue_oca`, set the *Job description pattern* of the input exchange
  type, e.g. `Process WMS inventory report exchange {identifier}`, to give the
  processing jobs a meaningful description.
