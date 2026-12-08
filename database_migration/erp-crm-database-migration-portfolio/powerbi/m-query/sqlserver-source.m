let
    Source = Sql.Database("Euroamerasia\CCTC", "ERP_CRM"),
    View = Source{[Schema="erp_crm", Item="vw_order_details"]}[Data]
in
    View
