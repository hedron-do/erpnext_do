# Historical/authorized e-CF module document-code mapping.
# This is not a compliance declaration and must be confirmed against DGII before release.

ECF_DOCUMENT_TYPES = {
	"31": "Credit Fiscal Invoice",
	"32": "Consumer Invoice",
	"33": "Debit Note",
	"34": "Credit Note",
	"41": "Electronic Purchase",
	"43": "Minor Expense",
	"44": "Special Regime",
	"45": "Governmental",
	"46": "Export",
	"47": "Payments to Foreign Entities",
}

ECF_ENDPOINTS = {
	"seed": "/autenticacion/api/autenticacion/semilla",
	"validate_seed": "/autenticacion/api/autenticacion/validarsemilla",
	"reception": "/recepcion/api/facturaselectronicas",
	"consumer_reception": "/recepcionfc/api/recepcion/ecf",
	"trackid_status": "/consultatrackids/api/trackids/consulta",
	"result_status": "/consultaresultado/api/consultas/estado",
	"directory_lookup": "/consultadirectorio/api/consultas/obtenerdirectorioporrnc",
	"directory_listing": "/consultadirectorio/api/consultas/listado",
}
