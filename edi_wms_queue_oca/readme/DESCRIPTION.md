Queue job channel `root.edi.wms` for the exchanges with a warehouse
management system (WMS).

The WMS integrations run their jobs (exports, sends) on this channel, so
that their capacity can be limited apart from the other jobs.
