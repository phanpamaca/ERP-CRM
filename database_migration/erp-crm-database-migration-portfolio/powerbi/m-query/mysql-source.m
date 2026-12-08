let
    Source = MySQL.Database("localhost:3306", "erp_crm"),
    View = Source{[Schema="erp_crm", Item="vw_order_details"]}[Data]
in
    View
