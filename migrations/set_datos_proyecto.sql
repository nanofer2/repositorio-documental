USE `baavow6jpk72jcvjfeas`;

-- Desactivar temporalmente la revisión de llaves foráneas para una carga limpia (opcional, pero recomendado)
SET FOREIGN_KEY_CHECKS = 0;

-- Limpiar tablas si ya contienen datos
TRUNCATE TABLE `archivo_documento`;
TRUNCATE TABLE `version_documento`;
TRUNCATE TABLE `documento_palabra_clave`;
TRUNCATE TABLE `documento_relacion`;
TRUNCATE TABLE `documento`;
TRUNCATE TABLE `palabra_clave`;
TRUNCATE TABLE `categoria`;
TRUNCATE TABLE `tipo_documento`;

-- =============================================================================
-- 1. TABLA: tipo_documento (15 registros)
-- =============================================================================
INSERT INTO `tipo_documento` (`idtipo_documento`, `nombre`, `descripcion`) VALUES
(1, 'Política', 'Lineamientos generales y directrices corporativas'),
(2, 'Procedimiento', 'Descripción detallada de pasos para ejecutar una actividad'),
(3, 'Instructivo', 'Guía específica para operar un equipo o realizar una tarea puntual'),
(4, 'Manual', 'Documento integral de referencia operativa o técnica'),
(5, 'Formato', 'Plantilla estandarizada para el registro de información'),
(6, 'Plano Técnico', 'Representación gráfica de ingeniería o arquitectura'),
(7, 'Especificación Técnica', 'Requisitos técnicos detallados de materiales o equipos'),
(8, 'Informe Técnico', 'Resultados de análisis, pruebas o inspecciones'),
(9, 'Contrato', 'Acuerdo legal vinculante entre partes'),
(10, 'Acta', 'Registro oficial de reuniones, acuerdos y compromisos'),
(11, 'Memoria de Cálculo', 'Justificación matemática y técnica de diseños'),
(12, 'Plan de Calidad', 'Estrategia y controles para asegurar estándares de calidad'),
(13, 'Matriz de Riesgos', 'Identificación y evaluación de peligros y riesgos operativos'),
(14, 'Certificado', 'Documento oficial que avala cumplimiento o calibración'),
(15, 'Ficha Técnica', 'Resumen de características principales de un producto o activo');

-- =============================================================================
-- 2. TABLA: categoria (15 registros - Incluye jerarquía padre/hijo)
-- =============================================================================
INSERT INTO `categoria` (`idcategoria`, `idcategoriapadre`, `nombre`) VALUES
(1, NULL, 'Gestión Corporativa'),
(2, NULL, 'Ingeniería y Diseño'),
(3, NULL, 'Operaciones y Mantenimiento'),
(4, NULL, 'Seguridad, Salud y Ambiente (HSE)'),
(5, NULL, 'Legal y Cumplimiento'),
(6, 1, 'Calidad y Procesos'),
(7, 1, 'Recursos Humanos'),
(8, 2, 'Ingeniería Civil y Estructural'),
(9, 2, 'Ingeniería Eléctrica e Instrumentación'),
(10, 2, 'Ingeniería Mecánica y Tuberías'),
(11, 3, 'Mantenimiento Preventivo'),
(12, 3, 'Control de Producción'),
(13, 4, 'Seguridad Industrial'),
(14, 4, 'Gestión Ambiental'),
(15, 5, 'Contratación y Adquisiciones');

-- =============================================================================
-- 3. TABLA: documento (15 registros)
-- =============================================================================
INSERT INTO `documento` (`iddocumento`, `idtipo_documento`, `idcategoria`, `codigo`, `titulo`, `descripcion`, `disciplina`, `proyecto`, `idioma`, `fecha_creacion`, `fecha_vigencia`, `estado`) VALUES
(1, 1, 6, 'POL-CAL-001', 'Política Integral de Calidad', 'Directrices corporativas de calidad', 'Calidad', 'Corporativo', 'Español', '2025-01-10', '2028-01-10', 1),
(2, 2, 6, 'PRO-CAL-002', 'Control de Documentos y Registros', 'Procedimiento para gestión documental', 'Calidad', 'Corporativo', 'Español', '2025-01-15', '2028-01-15', 1),
(3, 4, 13, 'MAN-HSE-001', 'Manual de Seguridad Industrial', 'Normas generales de seguridad en planta', 'HSE', 'Planta Norte', 'Español', '2025-02-01', '2027-02-01', 1),
(4, 6, 8, 'PLN-CIV-101', 'Plano de Cimentación Nave Principal', 'Detalles estructurales de zapatas y vigas', 'Civil', 'Expansión Fase II', 'Español', '2025-03-12', '2030-03-12', 1),
(5, 11, 8, 'MEM-CIV-102', 'Memoria de Cálculo Estructural Nave', 'Cálculo de cargas sísmicas y de viento', 'Civil', 'Expansión Fase II', 'Español', '2025-03-10', '2030-03-10', 1),
(6, 7, 9, 'ESP-ELE-201', 'Especificación de Transformadores 13.8kV', 'Requisitos técnicos para subestación', 'Eléctrica', 'Subestación Sur', 'Inglés', '2025-04-05', '2028-04-05', 1),
(7, 3, 11, 'INS-MNT-015', 'Instructivo de Alineación Láser de Bombas', 'Pasos para alineación de ejes rotativos', 'Mecánica', 'Planta Norte', 'Español', '2025-05-20', '2027-05-20', 1),
(8, 5, 13, 'FOR-HSE-045', 'Formato de Permiso de Trabajo en Altura', 'Checklist de seguridad para trabajos > 1.8m', 'HSE', 'Corporativo', 'Español', '2025-06-01', '2027-06-01', 1),
(9, 13, 14, 'MAT-AMB-003', 'Matriz de Aspectos e Impactos Ambientales', 'Evaluación de impactos por proceso', 'Ambiental', 'Planta Norte', 'Español', '2025-06-15', '2026-06-15', 1),
(10, 9, 15, 'CON-LEG-089', 'Contrato de Suministro de Equipos Rotativos', 'Contrato marco con proveedor internacional', 'Legal', 'Expansión Fase II', 'Inglés', '2025-07-01', '2027-07-01', 1),
(11, 8, 10, 'INF-MEC-012', 'Informe de Inspección Ultrasónica Tuberías', 'Resultados de ensayos no destructivos', 'Mecánica', 'Oleoducto Central', 'Español', '2025-08-10', '2026-08-10', 1),
(12, 12, 6, 'PCA-CAL-009', 'Plan de Calidad Proyecto Expansión', 'Plan de inspección y ensayos (PIE)', 'Calidad', 'Expansión Fase II', 'Español', '2025-02-20', '2027-02-20', 1),
(13, 10, 1, 'ACT-GER-034', 'Acta de Comité Directivo Q3', 'Revisión de indicadores y presupuesto', 'Gerencia', 'Corporativo', 'Español', '2025-09-30', '2026-09-30', 1),
(14, 14, 9, 'CER-ELE-077', 'Certificado de Calibración Analizador Redes', 'Certificado emitido por laboratorio acreditado', 'Instrumentación', 'Subestación Sur', 'Español', '2025-10-12', '2026-10-12', 0),
(15, 15, 10, 'FIC-MEC-305', 'Ficha Técnica Bomba Centrífuga P-101A', 'Curvas de operación y materiales', 'Mecánica', 'Planta Norte', 'Inglés', '2025-11-05', '2030-11-05', 1);

-- =============================================================================
-- 4. TABLA: palabra_clave (15 registros - Campo nombre es UNIQUE)
-- =============================================================================
INSERT INTO `palabra_clave` (`idpalabra_clave`, `nombre`) VALUES
(1, 'Calidad'),
(2, 'ISO 9001'),
(3, 'Seguridad'),
(4, 'Trabajo en Altura'),
(5, 'Cimentación'),
(6, 'Estructuras'),
(7, 'Alta Tensión'),
(8, 'Subestación'),
(9, 'Mantenimiento'),
(10, 'Bombas Centrífugas'),
(11, 'Medio Ambiente'),
(12, 'Contratos'),
(13, 'Ensayos No Destructivos'),
(14, 'Calibración'),
(15, 'Auditoría');

-- =============================================================================
-- 5. TABLA: documento_palabra_clave (18 registros)
-- =============================================================================
INSERT INTO `documento_palabra_clave` (`iddocumento`, `idpalabra_clave`) VALUES
(1, 1),
(1, 2),
(2, 1),
(2, 2),
(2, 15),
(3, 3),
(4, 5),
(4, 6),
(5, 5),
(5, 6),
(6, 7),
(6, 8),
(7, 9),
(7, 10),
(8, 3),
(8, 4),
(9, 11),
(10, 12),
(11, 13),
(14, 14),
(15, 10);

-- =============================================================================
-- 6. TABLA: version_documento (18 registros)
-- Nota: Se respeta el nombre de columna 'es_vesrion_vigente' del script original
-- =============================================================================
INSERT INTO `version_documento` (`idversion_documento`, `iddocumento`, `numero_version`, `observaciones`, `fecha_publicacion`, `es_vesrion_vigente`) VALUES
(1, 1, '1.0', 'Emisión inicial', '2025-01-10', 1),
(2, 2, '1.0', 'Emisión para revisión', '2025-01-15', 0),
(3, 2, '2.0', 'Aprobado para uso', '2025-02-01', 1),
(4, 3, '1.0', 'Edición 2025', '2025-02-01', 1),
(5, 4, 'Rev A', 'Emitido para construcción', '2025-03-12', 0),
(6, 4, 'Rev B', 'Actualización de pernos de anclaje', '2025-04-02', 1),
(7, 5, '1.0', 'Cálculo definitivo', '2025-03-10', 1),
(8, 6, '1.0', 'Emitido para licitación', '2025-04-05', 1),
(9, 7, '1.0', 'Versión inicial', '2025-05-20', 1),
(10, 8, '1.0', 'Formato vigente', '2025-06-01', 1),
(11, 9, '1.0', 'Revisión anual', '2025-06-15', 1),
(12, 10, '1.0', 'Contrato firmado', '2025-07-01', 1),
(13, 11, '1.0', 'Informe final', '2025-08-10', 1),
(14, 12, '1.0', 'Aprobado por cliente', '2025-02-20', 1),
(15, 13, '1.0', 'Acta aprobada', '2025-09-30', 1),
(16, 14, '1.0', 'Certificado vencido', '2025-10-12', 1),
(17, 15, '1.0', 'Data sheet proveedor', '2025-11-05', 1);

-- =============================================================================
-- 7. TABLA: archivo_documento (17 registros)
-- =============================================================================
INSERT INTO `archivo_documento` (`idarchivo_documento`, `idversion_documento`, `nombre_archivo`, `formato`, `tamanio`, `ubicacion`, `checksum`) VALUES
(1, 1, 'POL-CAL-001_v1.pdf', 'PDF', '450 KB', '/repo/calidad/2025/', 'a1b2c3d4e5f60001'),
(2, 2, 'PRO-CAL-002_v1.docx', 'DOCX', '1.2 MB', '/repo/calidad/historico/', 'a1b2c3d4e5f60002'),
(3, 3, 'PRO-CAL-002_v2.pdf', 'PDF', '890 KB', '/repo/calidad/2025/', 'a1b2c3d4e5f60003'),
(4, 4, 'MAN-HSE-001_v1.pdf', 'PDF', '5.4 MB', '/repo/hse/2025/', 'a1b2c3d4e5f60004'),
(5, 5, 'PLN-CIV-101_RevA.dwg', 'DWG', '14.2 MB', '/repo/proyectos/exp/hist/', 'a1b2c3d4e5f60005'),
(6, 6, 'PLN-CIV-101_RevB.dwg', 'DWG', '15.1 MB', '/repo/proyectos/exp/civ/', 'a1b2c3d4e5f60006'),
(7, 6, 'PLN-CIV-101_RevB.pdf', 'PDF', '3.8 MB', '/repo/proyectos/exp/civ/', 'a1b2c3d4e5f60007'),
(8, 7, 'MEM-CIV-102_v1.pdf', 'PDF', '6.1 MB', '/repo/proyectos/exp/civ/', 'a1b2c3d4e5f60008'),
(9, 8, 'ESP-ELE-201_v1.pdf', 'PDF', '2.3 MB', '/repo/proyectos/sub/ele/', 'a1b2c3d4e5f60009'),
(10, 9, 'INS-MNT-015_v1.pdf', 'PDF', '1.1 MB', '/repo/mantenimiento/', 'a1b2c3d4e5f60010'),
(11, 10, 'FOR-HSE-045_v1.xlsx', 'XLSX', '320 KB', '/repo/hse/formatos/', 'a1b2c3d4e5f60011'),
(12, 11, 'MAT-AMB-003_v1.xlsx', 'XLSX', '780 KB', '/repo/ambiental/', 'a1b2c3d4e5f60012'),
(13, 12, 'CON-LEG-089_firmado.pdf', 'PDF', '8.5 MB', '/repo/legal/contratos/', 'a1b2c3d4e5f60013'),
(14, 13, 'INF-MEC-012_v1.pdf', 'PDF', '4.7 MB', '/repo/oleoducto/ndt/', 'a1b2c3d4e5f60014'),
(15, 14, 'PCA-CAL-009_v1.pdf', 'PDF', '1.9 MB', '/repo/proyectos/exp/cal/', 'a1b2c3d4e5f60015'),
(16, 15, 'ACT-GER-034_v1.pdf', 'PDF', '610 KB', '/repo/gerencia/actas/', 'a1b2c3d4e5f60016'),
(17, 17, 'FIC-MEC-305_v1.pdf', 'PDF', '1.5 MB', '/repo/planta/equipos/', 'a1b2c3d4e5f60017');

-- =============================================================================
-- 8. TABLA: documento_relacion (15 registros)
-- =============================================================================
INSERT INTO `documento_relacion` (`iddocumento_relacion`, `iddocumento_origen`, `iddocumento_destino`, `tipo_relacion`) VALUES
(1, 2, 1, 'Desarrolla / Implementa'),
(2, 4, 5, 'Sustentado en'),
(3, 5, 4, 'Soporte técnico de'),
(4, 8, 3, 'Anexo de'),
(5, 7, 15, 'Aplica a equipo'),
(6, 10, 6, 'Incluye especificación'),
(7, 10, 15, 'Adquisición de'),
(8, 12, 1, 'Alineado con'),
(9, 12, 2, 'Referencia procedimiento'),
(10, 12, 4, 'Controla ejecución de'),
(11, 11, 12, 'Evidencia de cumplimiento'),
(12, 14, 6, 'Valida equipo de'),
(13, 9, 3, 'Complementa a'),
(14, 13, 12, 'Aprueba presupuesto de'),
(15, 7, 3, 'Cumple normativa de');

SET FOREIGN_KEY_CHECKS = 1;
-- ```[cite: 1]

-- ### Notas sobre los datos generados:
-- * **Integridad referencial:** Todos los `INSERT` están ordenados jerárquicamente (primero catálogos base como `tipo_documento`, `categoria` y `palabra_clave`, luego `documento`, y finalmente las tablas transaccionales/relacionales) para evitar errores de llaves foráneas (`FOREIGN KEY`).
-- * **Jerarquía en `categoria`:** Los primeros 5 registros son categorías raíz (`idcategoriapadre = NULL`) y los siguientes 10 son subcategorías enlazadas a las anteriores.
-- * **Versionado múltiple:** Documentos como el `2` (`PRO-CAL-002`) y el `4` (`PLN-CIV-101`) incluyen tanto versiones históricas (`es_vesrion_vigente = 0`) como vigentes (`1`), y múltiples archivos asociados a una misma versión (ej. `.dwg` y `.pdf`).