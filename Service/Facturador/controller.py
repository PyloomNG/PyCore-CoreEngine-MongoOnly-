from models import ModeloFactura, ModeloFirmaElectronica
import xml.etree.ElementTree as ET
from lxml import etree
import datetime

class ControladorFactura:
    def __init__(self):
        self.modelo = ModeloFactura()
    
    def crear_factura(self, datos_factura):
        """Genera el XML completo de la factura"""
        fecha_emision = datetime.datetime.strptime(datos_factura["fechaEmision"], "%d/%m/%Y")
        clave_acceso = self.modelo.generar_clave_acceso(
            fecha_emision,
            datos_factura["ruc"],
            "01",  # Código para factura
            datos_factura["estab"] + datos_factura["ptoEmi"],
            datos_factura["secuencial"]
        )
        
        datos_factura["claveAcceso"] = clave_acceso
        datos_factura["ambiente"] = self.modelo.ambiente
        datos_factura["tipoEmision"] = self.modelo.tipo_emision
        
        xml_str = self._generar_xml_completo(datos_factura)
        return xml_str, clave_acceso
    
    def _generar_xml_completo(self, datos):
        """Genera el XML con todos los campos requeridos"""
        factura = ET.Element("factura", attrib={
            "id": "comprobante",
            "version": self.modelo.version
        })
        
        # Info Tributaria
        self._agregar_info_tributaria(factura, datos)
        
        # Info Factura
        self._agregar_info_factura(factura, datos)
        
        # Detalles
        self._agregar_detalles(factura, datos)
        
        # Info Adicional
        if "infoAdicional" in datos:
            self._agregar_info_adicional(factura, datos)
        
        xml_str = ET.tostring(factura, encoding="utf-8").decode()
        return '<?xml version="1.0" encoding="UTF-8"?>\n' + xml_str
    
    def _agregar_info_tributaria(self, parent, datos):
        """Agrega la sección de información tributaria"""
        info_tributaria = ET.SubElement(parent, "infoTributaria")
        
        campos = [
            ("ambiente", self.modelo.ambiente),
            ("tipoEmision", self.modelo.tipo_emision),
            ("razonSocial", datos["razonSocial"]),
            ("nombreComercial", datos.get("nombreComercial", "")),
            ("ruc", datos["ruc"]),
            ("claveAcceso", datos["claveAcceso"]),
            ("codDoc", "01"),  # 01: Factura
            ("estab", datos["estab"]),
            ("ptoEmi", datos["ptoEmi"]),
            ("secuencial", datos["secuencial"]),
            ("dirMatriz", datos["dirMatriz"])
        ]
        
        for tag, text in campos:
            ET.SubElement(info_tributaria, tag).text = str(text)
    
    def _agregar_info_factura(self, parent, datos):
        """Agrega la sección de información de la factura"""
        info_factura = ET.SubElement(parent, "infoFactura")
        
        # Campos básicos
        campos_basicos = [
            ("fechaEmision", datos["fechaEmision"]),
            ("dirEstablecimiento", datos.get("dirEstablecimiento", "")),
            ("obligadoContabilidad", datos["obligadoContabilidad"]),
            ("tipoIdentificacionComprador", datos["tipoIdentificacionComprador"]),
            ("razonSocialComprador", datos["razonSocialComprador"]),
            ("identificacionComprador", datos["identificacionComprador"]),
            ("totalSinImpuestos", datos["totalSinImpuestos"]),
            ("totalDescuento", datos.get("totalDescuento", "0.00")),
            ("importeTotal", datos["importeTotal"]),
            ("moneda", datos.get("moneda", "DOLAR"))
        ]
        
        for tag, text in campos_basicos:
            ET.SubElement(info_factura, tag).text = str(text)
        
        # Impuestos
        if "impuestos" in datos:
            total_con_impuestos = ET.SubElement(info_factura, "totalConImpuestos")
            for impuesto in datos["impuestos"]:
                self._agregar_impuesto(total_con_impuestos, impuesto)
        
        # Pagos
        if "pagos" in datos:
            pagos = ET.SubElement(info_factura, "pagos")
            for pago in datos["pagos"]:
                self._agregar_pago(pagos, pago)
    
    def _agregar_detalles(self, parent, datos):
        """Agrega los detalles de los productos/servicios"""
        detalles = ET.SubElement(parent, "detalles")
        
        for detalle in datos["detalles"]:
            detalle_element = ET.SubElement(detalles, "detalle")
            
            campos_detalle = [
                ("codigoPrincipal", detalle.get("codigoPrincipal")),
                ("codigoAuxiliar", detalle.get("codigoAuxiliar")),
                ("descripcion", detalle["descripcion"]),
                ("cantidad", detalle["cantidad"]),
                ("precioUnitario", detalle["precioUnitario"]),
                ("descuento", detalle.get("descuento", "0.00")),
                ("precioTotalSinImpuesto", detalle["precioTotalSinImpuesto"])
            ]
            
            for tag, text in campos_detalle:
                if text is not None:
                    ET.SubElement(detalle_element, tag).text = str(text)
            
            # Impuestos del detalle
            if "impuestos" in detalle:
                impuestos = ET.SubElement(detalle_element, "impuestos")
                for impuesto in detalle["impuestos"]:
                    self._agregar_impuesto_detalle(impuestos, impuesto)
    
    def _agregar_info_adicional(self, parent, datos):
        """Agrega información adicional"""
        info_adicional = ET.SubElement(parent, "infoAdicional")
        
        for campo in datos["infoAdicional"]:
            ET.SubElement(
                info_adicional,
                "campoAdicional",
                attrib={"nombre": campo["nombre"]}
            ).text = campo["valor"]
    
    def _agregar_impuesto(self, parent, impuesto):
        """Agrega un impuesto a la sección de totales"""
        total_impuesto = ET.SubElement(parent, "totalImpuesto")
        
        campos = [
            ("codigo", impuesto["codigo"]),
            ("codigoPorcentaje", impuesto["codigoPorcentaje"]),
            ("baseImponible", impuesto["baseImponible"]),
            ("valor", impuesto["valor"])
        ]
        
        for tag, text in campos:
            ET.SubElement(total_impuesto, tag).text = str(text)
    
    def _agregar_impuesto_detalle(self, parent, impuesto):
        """Agrega un impuesto a un detalle"""
        impuesto_element = ET.SubElement(parent, "impuesto")
        
        campos = [
            ("codigo", impuesto["codigo"]),
            ("codigoPorcentaje", impuesto["codigoPorcentaje"]),
            ("tarifa", impuesto.get("tarifa", "0.00")),
            ("baseImponible", impuesto["baseImponible"]),
            ("valor", impuesto["valor"])
        ]
        
        for tag, text in campos:
            ET.SubElement(impuesto_element, tag).text = str(text)
    
    def _agregar_pago(self, parent, pago):
        """Agrega información de pago"""
        pago_element = ET.SubElement(parent, "pago")
        
        campos = [
            ("formaPago", pago["formaPago"]),
            ("total", pago["total"]),
            ("plazo", pago.get("plazo")),
            ("unidadTiempo", pago.get("unidadTiempo"))
        ]
        
        for tag, text in campos:
            if text is not None:
                ET.SubElement(pago_element, tag).text = str(text)

class ControladorFirma:
    def __init__(self, certificado_path, password):
        self.modelo = ModeloFirmaElectronica(certificado_path, password)
    
    def firmar_factura(self, xml_str):
        """Firma el XML de la factura"""
        private_key, cert = self.modelo.cargar_certificado()
        return self.modelo.firmar_xml(xml_str, private_key, cert)