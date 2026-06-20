
from controller import ControladorFactura, ControladorFirma 
import datetime

def main():
    try:
        # 1. Configuración inicial
        certificado_path = "certificado.p12"
        password = "aas2010Aanderson"
        
        # 2. Datos completos de ejemplo para la factura
        datos_factura = {
            "razonSocial": "EMPRESA EJEMPLO SA",
            "nombreComercial": "COMERCIAL EJEMPLO",
            "ruc": "1234567890001",
            "estab": "001",
            "ptoEmi": "001",
            "secuencial": "000000001",
            "dirMatriz": "AV. PRINCIPAL 123, QUITO",
            "dirEstablecimiento": "AV. PRINCIPAL 123, QUITO",
            "fechaEmision": datetime.datetime.now().strftime("%d/%m/%Y"),
            "obligadoContabilidad": "SI",
            "tipoIdentificacionComprador": "04",
            "razonSocialComprador": "CLIENTE EJEMPLO SA",
            "identificacionComprador": "0987654321001",
            "direccionComprador": "AV. SECUNDARIA 456, QUITO",
            "totalSinImpuestos": "100.00",
            "totalDescuento": "0.00",
            "impuestos": [
                {
                    "codigo": "2",  # IVA
                    "codigoPorcentaje": "2",  # 12%
                    "baseImponible": "100.00",
                    "valor": "12.00"
                }
            ],
            "propina": "0.00",
            "importeTotal": "112.00",
            "moneda": "DOLAR",
            "pagos": [
                {
                    "formaPago": "01",  # Efectivo
                    "total": "112.00"
                }
            ],
            "detalles": [
                {
                    "codigoPrincipal": "PROD001",
                    "descripcion": "PRODUCTO DE EJEMPLO",
                    "cantidad": "1.00",
                    "precioUnitario": "100.00",
                    "descuento": "0.00",
                    "precioTotalSinImpuesto": "100.00",
                    "impuestos": [
                        {
                            "codigo": "2",
                            "codigoPorcentaje": "2",
                            "tarifa": "12.00",
                            "baseImponible": "100.00",
                            "valor": "12.00"
                        }
                    ]
                }
            ],
            "infoAdicional": [
                {"nombre": "Email", "valor": "cliente@ejemplo.com"},
                {"nombre": "Teléfono", "valor": "022222222"}
            ]
        }
        
        # 3. Generar factura
        controlador_factura = ControladorFactura()
        xml_factura, clave_acceso = controlador_factura.crear_factura(datos_factura)
        
        print("XML generado correctamente")
        print("Clave de acceso:", clave_acceso)
        
        # Guardar XML sin firmar
        with open("factura_sin_firma.xml", "w", encoding="utf-8") as f:
            f.write(xml_factura)
        
        # 4. Firmar factura
        controlador_firma = ControladorFirma(certificado_path, password)
        xml_firmado = controlador_firma.firmar_factura(xml_factura)
        
        print("\nXML firmado correctamente")
        
        # Guardar XML firmado
        with open("factura_firmada.xml", "w", encoding="utf-8") as f:
            f.write(xml_firmado)
        
        print("\nProceso completado. Archivos generados:")
        print("- factura_sin_firma.xml")
        print("- factura_firmada.xml")
        
        # 5. (Opcional) Envío al SRI - Comentado como solicitado
        # print("\nPara enviar al SRI, usar el archivo factura_firmada.xml")
        # print("via el módulo correspondiente de comunicación con el SRI")
        
    except Exception as e:
        print(f"\nError en el proceso: {str(e)}")

if __name__ == "__main__":
    main()