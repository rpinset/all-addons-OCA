Give the channel a capacity in the queue job configuration, e.g. with
the `ODOO_QUEUE_JOB_CHANNELS` environment variable or the
`[queue_job] channels` option:

    root:4,root.edi.wms:1

Without it, the jobs of the channel run with no limit of their own.
