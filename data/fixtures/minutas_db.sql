PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS minutas;
DROP TABLE IF EXISTS tipos_documento;
DROP TABLE IF EXISTS areas_derecho;

CREATE TABLE areas_derecho (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE
);

CREATE TABLE tipos_documento (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL UNIQUE
);

CREATE TABLE minutas (
    id INTEGER PRIMARY KEY,
    archivo TEXT NOT NULL,
    extension TEXT,
    area_derecho_id INTEGER NOT NULL,
    tipo_documento_id INTEGER NOT NULL,
    FOREIGN KEY (area_derecho_id) REFERENCES areas_derecho(id),
    FOREIGN KEY (tipo_documento_id) REFERENCES tipos_documento(id)
);

CREATE INDEX idx_minutas_area ON minutas(area_derecho_id);
CREATE INDEX idx_minutas_tipo ON minutas(tipo_documento_id);
CREATE INDEX idx_minutas_archivo ON minutas(archivo);

BEGIN TRANSACTION;
INSERT INTO areas_derecho (id, nombre) VALUES (1, 'Derecho Administrativo');
INSERT INTO areas_derecho (id, nombre) VALUES (2, 'Derecho Civil');
INSERT INTO areas_derecho (id, nombre) VALUES (3, 'Derecho Comercial y Societario');
INSERT INTO areas_derecho (id, nombre) VALUES (4, 'Derecho Constitucional');
INSERT INTO areas_derecho (id, nombre) VALUES (5, 'Derecho Laboral');
INSERT INTO areas_derecho (id, nombre) VALUES (6, 'Derecho de Familia');
INSERT INTO areas_derecho (id, nombre) VALUES (7, 'Derecho del Consumidor');
INSERT INTO areas_derecho (id, nombre) VALUES (8, 'Notarial y Registral');
INSERT INTO areas_derecho (id, nombre) VALUES (9, 'Otros');
INSERT INTO areas_derecho (id, nombre) VALUES (10, 'Propiedad Horizontal e Inmobiliario');
INSERT INTO areas_derecho (id, nombre) VALUES (11, 'Sucesiones');
INSERT INTO tipos_documento (id, nombre) VALUES (1, 'Actas y societario');
INSERT INTO tipos_documento (id, nombre) VALUES (2, 'Acuerdos/Transacciones');
INSERT INTO tipos_documento (id, nombre) VALUES (3, 'Contratos');
INSERT INTO tipos_documento (id, nombre) VALUES (4, 'Declaraciones');
INSERT INTO tipos_documento (id, nombre) VALUES (5, 'Demandas');
INSERT INTO tipos_documento (id, nombre) VALUES (6, 'Derechos de petición');
INSERT INTO tipos_documento (id, nombre) VALUES (7, 'Minutas notariales');
INSERT INTO tipos_documento (id, nombre) VALUES (8, 'Otros');
INSERT INTO tipos_documento (id, nombre) VALUES (9, 'Poderes');
INSERT INTO tipos_documento (id, nombre) VALUES (10, 'Procesos sucesorales');
INSERT INTO tipos_documento (id, nombre) VALUES (11, 'Solicitudes administrativas');
INSERT INTO tipos_documento (id, nombre) VALUES (12, 'Tutelas');
INSERT INTO tipos_documento (id, nombre) VALUES (13, 'Títulos valores');
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (1, 'Acción de Cumplimiento - Civil.docx', '.docx', 1, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (2, 'Acción de nulidad - Administrativo.doc', '.doc', 1, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (3, 'Demanda de nulidad y restablecimiento del derecho - Administrativo.docx', '.docx', 1, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (4, 'Queja por mala prestación de los servicios públicos domiciliarios - Administrativo.docx', '.docx', 1, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (5, 'Recurso de reposición y en subsidio de apelación contra un proceso por servicios de telecomunicación - Administrativo.docx', '.docx', 1, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (6, 'Memorial terminación proceso por transacción.doc', '.doc', 2, 2);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (7, 'Contrato de prestación de servicios - Contractual.docx', '.docx', 2, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (8, 'Solicitud de medidas cautelares en proceso ejecutivo - Civil.docx', '.docx', 2, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (9, 'Carta preaviso a arrendatario  - Civil.doc', '.doc', 2, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (10, 'Carta Preaviso Arrendador - Civil.doc', '.doc', 2, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (11, 'Excepciones Mandamiento de Pago - Civil.doc', '.doc', 2, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (12, 'Levantamiento de medidas cautelares - Civil.docx', '.docx', 2, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (13, 'Proceso Divisorio Sin División Material - Civil.docx', '.docx', 2, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (14, 'PODER CONTRAER MATRIMONIO CIVIL.docx', '.docx', 2, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (15, 'Revocatoria de poder - Civil.docx', '.docx', 2, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (16, 'Minuta Solicitud títulos judiciales - Civil (1).docx', '.docx', 2, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (17, 'Minuta Solicitud títulos judiciales - Civil.docx', '.docx', 2, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (18, 'CONSTITUCION DE SOCIEDAD ANONIMA NOTARIA 68 BOGOTA.pdf', '.pdf', 3, 1);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (19, 'CONSTITUCION DE SOCIEDAD EN COMANDITA SIMPLE NOTARIA 68 BOGOTA.pdf', '.pdf', 3, 1);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (20, 'CONSTITUCION DE SOCIEDAD LIMITADA NOTARIA 68 BOGOTA.pdf', '.pdf', 3, 1);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (21, 'Modelo de Escritura Pública para Disolución de Sociedad Notaria 68 Bogota.pdf', '.pdf', 3, 1);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (22, 'Contrato de arrendamiento de local comercial - Comercial.docx', '.docx', 3, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (23, 'Terminación de contrato de arrendamiento del inmueble - Comercial.docx', '.docx', 3, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (24, 'CONSTITUCION DE EMPRESA TIPO SAS NOTARIA 68 BOGOTA.pdf', '.pdf', 3, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (25, 'constitucion de empresa unipersonal.doc', '.doc', 3, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (26, 'FormatoPagare_comercial.doc', '.doc', 3, 13);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (27, '∩Letra de cambio - Civil.docx', '.docx', 3, 13);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (28, 'Derecho de petición general - Constitucional.docx', '.docx', 4, 6);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (29, 'Modelo de Documento de Derecho de Peticion Notaria 68 Bogota (1).pdf', '.pdf', 4, 6);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (30, 'Modelo de Documento de Derecho de Peticion Notaria 68 Bogota.pdf', '.pdf', 4, 6);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (31, 'Manejo Información Personal - Constitucional.docx', '.docx', 4, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (32, 'SOLICITUD ELIMINACIαN DE REPORTE NEGATIVO A LAS CENTRALES DE RIESGO - Constitucional.docx', '.docx', 4, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (33, 'Acción de tutela - educación - Constitucional.doc', '.doc', 4, 12);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (34, 'Acción de tutela - petición - Constitucional.doc', '.doc', 4, 12);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (35, 'Acción de tutela - salud - Constitucional.doc', '.doc', 4, 12);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (36, 'Tutela protección integral.docx', '.docx', 4, 12);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (37, 'Contrato de trabajo a término fijo  - Laboral.docx', '.docx', 5, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (38, 'Contrato de trabajo a término indefinido - Laboral.docx', '.docx', 5, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (39, 'Contrato de trabajo para empleada doméstica - Laboral.docx', '.docx', 5, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (40, 'Contrato Obra Labor - Laboral.doc', '.doc', 5, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (41, 'Terminación Contrato Laboral Justa Causa - Laboral.docx', '.docx', 5, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (42, 'Demanda laboral acoso.docx', '.docx', 5, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (43, 'Petición de reliquidación de pensión de vejez  - Fondos privados - Laboral.docx', '.docx', 5, 6);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (44, 'Denuncia acoso laboral Ministerio.docx', '.docx', 5, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (45, 'Minuta retroactivo pensional (ordinario laboral).docx', '.docx', 5, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (46, 'Queja desconexión laboral.doc', '.doc', 5, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (47, 'Declaración de existencia de unión marital de hecho - Familia.docx', '.docx', 6, 4);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (48, 'Demanda aumento cuota alimentos.docx', '.docx', 6, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (49, 'Demanda custodia.docx', '.docx', 6, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (50, 'Demanda fijación de visitas.doc', '.doc', 6, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (51, 'Demanda salida del país menor de edad.doc', '.doc', 6, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (52, 'Solicitud de medidas cautelares en el  proceso ejecutivo de alimentos - Familia.docx', '.docx', 6, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (53, 'afectacion a vivienda familiar.doc', '.doc', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (54, 'Afectación Vivienda - Familiar.docx', '.docx', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (55, 'cancelacion de afectacion a vivienda familiar.doc', '.doc', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (56, 'CANCELACION-AFECTACION-CONYUGE-FALLECIDO.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (57, 'CANCELACION-DE-PATRIMONIO-DE-FAMILIA-Y-VENTA-CASALOTE.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (58, 'CANCELACION-DE-PATRIMONIO-DE-FAMILIA-Y-VENTA-Propiedad-Horizontal.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (59, 'CANCELACION-PATRIMONIO-DE-FAMILIA-CON-CURADOR-.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (60, 'Escritura pública para afectación a vivienda familiar - Familia.docx', '.docx', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (61, 'Formato de Divorcio Notaria 68.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (62, 'Formato migración salida del menor - Familia.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (63, 'Inventario Solemne Bienes Menores.doc', '.doc', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (64, 'permiso de trabajo menor de edad - Familiar.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (65, 'PERMISO-VENTA-INMUBLES-DE-MENORES-DE-EDAD.pdf', '.pdf', 6, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (66, 'Capitulaciones matrimoniales - Familia.docx', '.docx', 6, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (67, 'Cesación de efectos civiles de matrimonio - Familia.docx', '.docx', 6, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (68, 'Disminución cuota de alimentos.doc', '.doc', 6, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (69, 'Exoneración De Cuota Alimentaria - Familia.doc', '.doc', 6, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (70, 'Liquidación Conyugal Sin Divorcio - Familia.docx', '.docx', 6, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (71, 'Permiso salida menor_Familiar.docx', '.docx', 6, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (72, 'Protocolización en Colombia de matrimonio celebrado en el extranjero - Familia.docx', '.docx', 6, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (73, 'Minuta solicitud medidas de protección - Familiar.docx', '.docx', 6, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (74, 'Solicitud ante notaría de separación de cuerpos por mutuo acuerdo - Familia.docx', '.docx', 6, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (75, 'Solicitud de conciliación de cuota de alimentos - Familia.docx', '.docx', 6, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (76, 'Solicitud de disolución de sociedad patrimonial - Familiar.docx', '.docx', 6, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (77, 'Solicitud disolución sociedad conyugal sin bienes.doc', '.doc', 6, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (78, 'Solicitud por notaría de autorización de venta de propiedad de menor incapaz - Familia.doc', '.doc', 6, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (79, 'Acción de protección al consumidor - Consumidor.docx', '.docx', 7, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (80, 'Queja por inconformidad con el servicio financiero - Consumidor.docx', '.docx', 7, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (81, 'Solicitud de eliminación de material con datos personales ante la SIC  - Consumidor.docx', '.docx', 7, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (82, 'CANCELACION-PATRIMONIO-ICBF.pdf', '.pdf', 8, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (83, 'Modelo Poder General Completo Tipo 1.pdf', '.pdf', 8, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (84, 'Modelo Poder General Completo Tipo 2 Notaria 68 Bogota.pdf', '.pdf', 8, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (85, 'Poder General Sencillo Tipo 3.pdf', '.pdf', 8, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (86, 'Contrato de deposito - Contractual.doc', '.doc', 9, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (87, 'Contrato de fiducia mercantil - Contractual.docx', '.docx', 9, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (88, 'Solicitud suscripción acuerdo de apoyos.doc', '.doc', 9, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (89, 'Demanda declaración muerte presunta.doc', '.doc', 9, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (90, '2fd171_16a396dda4c04534bf1ae9b318056573.pdf', '.pdf', 9, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (91, 'CAMBIO-DE-GENERO.pdf', '.pdf', 9, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (92, 'CONSTITUCION-de-UNION-MARITAL-DE-HECHO-sin-HIJOS.pdf', '.pdf', 9, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (93, 'CONSTITUCION-REGIMEN-PATRIMONIAL-DEL-MISMO-SEXO.pdf', '.pdf', 9, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (94, 'DACION-EN-PAGO-Propiedad-Horizontal.pdf', '.pdf', 9, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (95, 'Formulario traspaso de vehiculos.pdf', '.pdf', 9, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (96, 'Descargos proceso sancionatorio.docx', '.docx', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (97, 'Formato de Reclamación Directa - derecho de retracto - Consumo.doc', '.doc', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (98, 'Memorial terminación proceso por pago.doc', '.doc', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (99, 'Proceso de insolvencia económica de persona natural no comerciante - Procesal.docx', '.docx', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (100, 'Queja en contra de abogado titulado - Disciplinario.docx', '.docx', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (101, 'Sin confirmar 438667.crdownload', '.crdownload', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (102, 'Sin confirmar 449007.crdownload', '.crdownload', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (103, 'Sin confirmar 518205.crdownload', '.crdownload', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (104, 'Sin confirmar 544850.crdownload', '.crdownload', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (105, 'Sin confirmar 559213.crdownload', '.crdownload', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (106, 'Sin confirmar 658468.crdownload', '.crdownload', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (107, 'Sin confirmar 733248.crdownload', '.crdownload', 9, 8);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (108, 'PODER_ESPECIAL 68.docx', '.docx', 9, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (109, 'PODERES ACTUALIZADOS 2020 PARA COMPRA.docx', '.docx', 9, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (110, 'PODERES ACTUALIZADOS 2020 PARA VENDER.docx', '.docx', 9, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (111, 'Revocatoria de poder abogado.docx', '.docx', 9, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (112, 'FORMATO - SOLICITUD DE MATRIMONIOS Nov 18 2020.docx', '.docx', 9, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (113, 'Solicitud licencia remunerada.doc', '.doc', 9, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (114, 'Solicitud redención de la pena.docx', '.docx', 9, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (115, 'Solicitud revaluación medidas de protección UNP.doc', '.doc', 9, 11);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (116, 'Acuerdo de servidumbre - Civil.docx', '.docx', 10, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (117, 'Contrato de compra venta de vehículo - Contractual.doc', '.doc', 10, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (118, 'promesacompraventa.doc', '.doc', 10, 3);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (119, 'CACELACION-HIPOTECA-Y-VENTA-Propiedad-Horizontal.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (120, 'cancelacion de hipoteca.doc', '.doc', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (121, 'CANCELACION-DE-USUFRUCTO-Y-CONSTITUCION-DE-DOMINIO-PLENO.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (122, 'CANCELACION-HIPOTECA-Y-VENTA-CASALOTE (1).pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (123, 'CANCELACION-HIPOTECA-Y-VENTA-CASALOTE.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (124, 'CANCELACION-HIPOTECA.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (125, 'Compraventa de bien inmueble - Contractual.doc', '.doc', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (126, 'CONSTITUCION-DE-HIPOTECA.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (127, 'CONSTITUCION-FIDEICOMISO-CASA-LOTE.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (128, 'DACION-EN-PAGO-CASA-LOTE.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (129, 'formatoventa de inmueble.doc', '.doc', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (130, 'VENTA-CASALOTE.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (131, 'VENTA-DERECHOS-DE-CUOTA.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (132, 'VENTA-Inmueble-sometido-a-regimen-Propiedad-Horizontal.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (133, 'VENTA-NUDA-PROPIEDAD-CASA-LOTE.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (134, 'VENTA-NUDA-PROPIEDAD-Propiedad-Horizontal.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (135, 'VENTA-Y-CONSTITUCION-DE-FIDEICOMISO-CASA-LOTE.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (136, 'VENTA-Y-CONSTITUCION-DE-FIDEICOMISO-Propiedad-Horizontal.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (137, 'VENTA-Y-CONSTITUCION-DE-USUFRUCTO-CASA-LOTE.pdf', '.pdf', 10, 7);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (138, 'Poder especial para venta de inmueble - Civil.docx', '.docx', 10, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (139, 'Demanda adjudicación de apoyos.docx', '.docx', 11, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (140, 'Demanda sucesión intestada.doc', '.doc', 11, 5);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (141, 'Poder sucesión Intestada Ante Notaria - Familia.doc', '.doc', 11, 9);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (142, 'Constitución Testamento Cerrado - Familia.doc', '.doc', 11, 10);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (143, 'MINUTA-DE-SUCESION-INTESTADA-CON-UN-CAUSANTE.pdf', '.pdf', 11, 10);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (144, 'Testamento Abierto - Familia.doc', '.doc', 11, 10);
INSERT INTO minutas (id, archivo, extension, area_derecho_id, tipo_documento_id) VALUES (145, 'Testamento abierto con herederos forzosos - Familia.docx', '.docx', 11, 10);
COMMIT;