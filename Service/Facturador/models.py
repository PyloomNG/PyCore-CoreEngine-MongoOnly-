from datetime import datetime
import random
import base64
import hashlib
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.serialization import pkcs12
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from lxml import etree

class ModeloFactura:
    def __init__(self, ambiente="1", tipo_emision="1"):
        self.ambiente = ambiente
        self.tipo_emision = tipo_emision
        self.version = "1.1.0"
    
    def generar_clave_acceso(self, fecha_emision, ruc, tipo_comprobante, serie, secuencial):
        """Genera la clave de acceso según especificaciones del SRI"""
        fecha = fecha_emision.strftime("%d%m%Y")
        codigo_numerico = str(random.randint(0, 99999999)).zfill(8)
        
        clave = (fecha + tipo_comprobante + ruc + self.ambiente + 
                serie + secuencial + codigo_numerico + self.tipo_emision)
        
        digito_verificador = self._calcular_digito_verificador(clave)
        return clave + digito_verificador
    
    def _calcular_digito_verificador(self, clave):
        """Algoritmo módulo 11 para dígito verificador"""
        factores = [2, 3, 4, 5, 6, 7]
        total = 0
        
        for i in range(len(clave)):
            pos = len(clave) - 1 - i
            factor = factores[i % len(factores)]
            total += int(clave[pos]) * factor
        
        mod = 11 - (total % 11)
        if mod == 11:
            return "0"
        elif mod == 10:
            return "1"
        return str(mod)

class ModeloFirmaElectronica:
    def __init__(self, certificado_path, password):
        self.certificado_path = certificado_path
        self.password = password
    
    def cargar_certificado(self):
        """Carga el certificado PKCS12 y devuelve clave privada y certificado"""
        with open(self.certificado_path, 'rb') as cert_file:
            private_key, cert, additional_certs = pkcs12.load_key_and_certificates(
                cert_file.read(),
                self.password.encode(),
                backend=default_backend()
            )
        return private_key, cert
    
    def firmar_xml(self, xml_str, private_key, cert):
        """Firma XML con XAdES-BES completo"""
        # Parsear XML
        parser = etree.XMLParser(remove_blank_text=True)
        root = etree.fromstring(xml_str.encode('utf-8'), parser=parser)
        
        # Crear estructura de firma
        signature = etree.Element(
            "{http://www.w3.org/2000/09/xmldsig#}Signature",
            nsmap={
                'ds': 'http://www.w3.org/2000/09/xmldsig#',
                'xades': 'http://uri.etsi.org/01903/v1.3.2#'
            }
        )
        
        # SignedInfo
        signed_info = self._crear_signed_info(root)
        signature.append(signed_info)
        
        # SignatureValue
        signature_value = self._crear_signature_value(signed_info, private_key)
        signature.append(signature_value)
        
        # KeyInfo
        key_info = self._crear_key_info(cert)
        signature.append(key_info)
        
        # Añadir firma al documento
        root.append(signature)
        
        return etree.tostring(
            root,
            encoding='UTF-8',
            xml_declaration=True,
            pretty_print=True
        ).decode('utf-8')
    
    def _crear_signed_info(self, root):
        """Crea el elemento SignedInfo completo"""
        signed_info = etree.Element("{http://www.w3.org/2000/09/xmldsig#}SignedInfo")
        
        # CanonicalizationMethod
        etree.SubElement(
            signed_info,
            "{http://www.w3.org/2000/09/xmldsig#}CanonicalizationMethod",
            Algorithm="http://www.w3.org/TR/2001/REC-xml-c14n-20010315"
        )
        
        # SignatureMethod
        etree.SubElement(
            signed_info,
            "{http://www.w3.org/2000/09/xmldsig#}SignatureMethod",
            Algorithm="http://www.w3.org/2001/04/xmldsig-more#rsa-sha256"
        )
        
        # Reference
        reference = etree.SubElement(
            signed_info,
            "{http://www.w3.org/2000/09/xmldsig#}Reference",
            URI=""
        )
        
        # Transforms
        transforms = etree.SubElement(
            reference,
            "{http://www.w3.org/2000/09/xmldsig#}Transforms"
        )
        etree.SubElement(
            transforms,
            "{http://www.w3.org/2000/09/xmldsig#}Transform",
            Algorithm="http://www.w3.org/2000/09/xmldsig#enveloped-signature"
        )
        
        # DigestMethod
        etree.SubElement(
            reference,
            "{http://www.w3.org/2000/09/xmldsig#}DigestMethod",
            Algorithm="http://www.w3.org/2001/04/xmlenc#sha256"
        )
        
        # DigestValue
        digest_value = hashlib.sha256(etree.tostring(root, method="c14n")).digest()
        etree.SubElement(
            reference,
            "{http://www.w3.org/2000/09/xmldsig#}DigestValue"
        ).text = base64.b64encode(digest_value).decode()
        
        return signed_info
    
    def _crear_signature_value(self, signed_info, private_key):
        """Calcula y crea el valor de la firma"""
        signed_info_str = etree.tostring(signed_info, method="c14n")
        signature = private_key.sign(
            signed_info_str,
            padding.PKCS1v15(),
            hashes.SHA256()
        )
        
        signature_value = etree.Element("{http://www.w3.org/2000/09/xmldsig#}SignatureValue")
        signature_value.text = base64.b64encode(signature).decode()
        return signature_value
    
    def _crear_key_info(self, cert):
        """Crea el elemento KeyInfo con el certificado"""
        key_info = etree.Element("{http://www.w3.org/2000/09/xmldsig#}KeyInfo")
        x509_data = etree.SubElement(key_info, "{http://www.w3.org/2000/09/xmldsig#}X509Data")
        
        cert_pem = cert.public_bytes(encoding=serialization.Encoding.PEM)
        cert_b64 = b"".join(cert_pem.splitlines()[1:-1])  # Remove PEM headers
        
        etree.SubElement(
            x509_data,
            "{http://www.w3.org/2000/09/xmldsig#}X509Certificate"
        ).text = cert_b64.decode()
        
        return key_info