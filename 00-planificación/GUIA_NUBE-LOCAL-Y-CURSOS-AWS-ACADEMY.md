# Guía de trabajo en nube y en local — equivalencias y cursos recomendados

**Módulos:** Sistemas de Big Data (5074) y Programación de Inteligencia Artificial.
**Versión:** 21/11/2026. Documento espejo: la misma copia está en `SBD/00-planificacion/` y en `PIA/00-planificación/`; si se modifica uno, hay que copiarlo al otro.

## 1. Para qué sirve

El alumnado del curso de especialización no tiene experiencia previa en cloud. La nube de AWS (AWS Academy + Learner Lab) es el entorno principal, pero **no puede ser el único**: si un servicio no está disponible, falla el acceso o se agota el crédito del laboratorio, la clase tiene que poder continuar.

Este documento fija dos cosas:

1. **Qué herramienta local equivale a cada servicio de AWS** y qué se pierde al cambiar de camino.
2. **Una convención de marcado** para que cada guion, práctica o tutorial indique si un paso es de nube, de local o de los dos.

## 2. Convención de marcado en guiones y prácticas

Cada bloque de trabajo (paso, apartado o celda) lleva una etiqueta:

| Etiqueta | Significado |
|---|---|
| `[NUBE]` | Solo se puede hacer en AWS. No hay equivalente local razonable. |
| `[AMBOS]` | Se hace igual en nube y en local; cambia la herramienta o el endpoint. |
| `[LOCAL]` | Solo tiene sentido en local (por ejemplo, instalar y configurar una MV). |

Plantilla recomendada de bloque:

```markdown
### Paso 3. Crear el contenedor de datos   [AMBOS]

- **Nube (S3):** `aws s3 mb s3://datos-ud2`
- **Local (MinIO):** `mc mb local/datos-ud2`
- **Local con LocalStack:** el mismo comando de arriba añadiendo
  `--endpoint-url=http://localhost:4566`
- **Qué se pierde en local:** políticas IAM, clases de almacenamiento,
  versionado gestionado y cifrado con KMS.
```

Reglas de uso:

- Si un paso es `[NUBE]` y el alumnado está en local, el guion debe decir **qué se hace en su lugar**: captura del resultado, demostración del profesor o salto justificado.
- Si un paso es `[AMBOS]`, **siempre** se escriben las dos variantes, aunque la local sea un simple cambio de URL.
- Las capturas de pantalla de la consola de AWS se marcan como `[NUBE]` para no confundirlas con el resultado local.
- Un guion no se considera terminado si algún paso no tiene etiqueta.

## 3. Tabla de equivalencias

### 3.1. Emulación de AWS

| Pieza | Alternativa local | Qué se pierde |
|---|---|---|
| Conjunto de servicios AWS (`aws cli`, `boto3`) | **LocalStack** (<https://docs.localstack.cloud/>) | Solo emula un subconjunto de servicios y de APIs; sin cuotas ni comportamiento real de red. |

LocalStack es la mejor opción cuando se quiere **no duplicar el guion**: los mismos comandos y el mismo código `boto3` funcionan apuntando a `http://localhost:4566`.

### 3.2. Almacenamiento

| Servicio AWS | Alternativa local | Qué se pierde |
|---|---|---|
| S3 (objetos) | **MinIO** (<https://min.io/>) | Políticas IAM, clases de almacenamiento, *lifecycle*, replicación entre regiones y cifrado gestionado con KMS. |
| EFS / FSx (ficheros) | NFS o Samba en una MV | Escalado y copias gestionadas. |
| EBS (discos) | Discos virtuales de la MV | Instantáneas y IOPS garantizadas. |
| Glacier (archivo) | Copia comprimida en disco | Coste y tiempos de recuperación reales. |

### 3.3. Bases de datos

| Servicio AWS | Alternativa local | Qué se pierde |
|---|---|---|
| RDS (PostgreSQL, MySQL) | PostgreSQL o MySQL instalados en la MV | Copias automáticas, *failover*, réplicas de lectura, *parameter groups*. |
| Aurora | PostgreSQL/MySQL local | Escalado y separación de cómputo y almacenamiento. |
| Redshift (analítico) | **ClickHouse** (<https://clickhouse.com/docs>) o PostgreSQL | Distribución de datos entre nodos, *Spectrum*, concurrencia real. |
| DynamoDB | MongoDB o SQLite | Escalado automático, *streams*, consistencia global. |
| ElastiCache | Redis o Memcached locales | Modo clúster y *failover*. |
| OpenSearch (búsquedas y vectores) | **OpenSearch/Elasticsearch local** (<https://docs.opensearch.org/>) o **Qdrant** | Servicio gestionado, escalado y seguridad integrada. |

### 3.4. Procesamiento y analítica

| Servicio AWS | Alternativa local | Qué se pierde |
|---|---|---|
| Athena (SQL sobre el lago) | **Trino** (<https://trino.io/docs/current/>) o **DuckDB** (<https://duckdb.org/docs/>) | Pago por consulta, catálogo gestionado, separación de almacenamiento y cómputo. |
| Glue (ETL) | **PySpark** o **Apache Hop** (<https://hop.apache.org/>) y **dbt** (<https://docs.getdbt.com/>) | Catálogo de datos gestionado, trabajos programados, *crawlers*. |
| Glue Data Catalog | **Hive Metastore** (<https://hive.apache.org/>) | Integración con el resto de servicios AWS. |
| EMR (clúster gestionado) | **Apache Spark** en local (`local[*]`) o en un clúster pequeño | Aprovisionamiento, escalado elástico y almacenamiento efímero (HDFS). |
| Kinesis (streaming) | **Apache Kafka** (<https://kafka.apache.org/documentation/>) o **Redpanda** | Integración con el ecosistema AWS, escalado y retención gestionada. |
| SQS / SNS (colas y avisos) | **RabbitMQ** (<https://www.rabbitmq.com/docs>) o Redis | Garantías de entrega y escalado gestionado. |
| Step Functions / MWAA (orquestación) | **Apache Airflow** (<https://airflow.apache.org/docs/>) o **Prefect** | Ejecución gestionada, integración con IAM y con servicios AWS. |
| Lambda (serverless) | Script de Python y cron, o LocalStack | Arranque por evento real, límites y escalado. |

### 3.5. Cómputo e infraestructura

| Servicio AWS | Alternativa local | Qué se pierde |
|---|---|---|
| EC2 | MV local (VirtualBox, KVM, Proxmox) | Redes, grupos de seguridad, IP elástica, AMI. |
| ECS / EKS | **Docker** o **Podman** y **k3s** (<https://docs.k3s.io/>) | Registro gestionado, escalado y balanceo. |
| IAM (usuarios, roles, políticas) | Usuarios y permisos del sistema operativo | **No hay equivalente razonable**: conviene explicarlo con capturas o con LocalStack. |
| VPC, subredes, grupos de seguridad | Red de la MV y `ufw`/`nftables` | Modelo real de aislamiento y enrutado. |
| Secrets Manager | Fichero `.env` o Vault | Rotación automática y auditoría. |
| CloudWatch | **Prometheus + Grafana** | Alarmas y métricas de servicios gestionados. |
| CloudFormation | **Terraform** (<https://developer.hashicorp.com/terraform/docs>) o **Ansible** | Estado y recursos gestionados por AWS. |

### 3.6. IA y machine learning

| Servicio AWS | Alternativa local | Qué se pierde |
|---|---|---|
| SageMaker (notebooks y entrenamiento) | **Jupyter** local con entorno pixi/Conda | Aprovisionamiento, instancias con GPU y trabajos gestionados. |
| SageMaker Model Registry / MLflow | **MLflow** (<https://mlflow.org/docs/latest/>) | Integración con el despliegue gestionado. |
| SageMaker Feature Store | **Feast** (<https://docs.feast.dev/>) | Consistencia *online/offline* gestionada. |
| SageMaker Endpoints | **FastAPI + uvicorn** o **Ollama** | Escalado, *autoscaling* y monitorización. |
| Bedrock (modelos fundacionales) | **Ollama** (<https://ollama.com/>) o **vLLM** (<https://docs.vllm.ai/>) | Catálogo de modelos, *guardrails* y facturación por uso. |
| Bedrock Knowledge Bases | **Chroma**, **Qdrant** o **pgvector** + RAG propio | Servicio gestionado de ingesta y recuperación. |
| Comprehend, Rekognition, Textract | spaCy, Whisper, YOLO, Tesseract en local | Calidad y cobertura de idiomas del servicio gestionado. |
| Polly / Transcribe | Piper, Coqui, Whisper | Voces y precisión del servicio real. |

## 4. Qué no se puede simular (y conviene no intentarlo)

- **IAM y permisos**: es la mitad del aprendizaje real de la nube y no tiene traducción local.
- **Cuotas, costes y facturación**: sin nube no se puede enseñar el impacto económico del diseño.
- **Servicios gestionados**: copias, *failover*, escalado automático y alta disponibilidad son precisamente lo que se compra.
- **Redes (VPC) y seguridad perimetral**.
- **Latencia y límites reales** de las APIs.

Cuando un contenido sea de este grupo, se marca `[NUBE]` y se resuelve con capturas, demostración del profesor o una práctica de lectura guiada.

## 5. Cursos recomendados de AWS Academy

Catálogo vigente (consultado en <https://aws.amazon.com/training/awsacademy/>, noviembre de 2026). Cada curso necesita **su propia clase, su propia inscripción y su propio laboratorio con créditos**: no se comparte el Learner Lab genérico.

| Nivel | Cursos disponibles |
|---|---|
| Foundational | Cloud Foundations, Generative AI Foundations, Machine Learning Foundations, Cloud Security Foundations, Data Center Technician, Engineering Operations Technicians |
| Associate | Cloud Architecting, Cloud Developing, Cloud Operations, Data Engineering, Machine Learning for Natural Language Processing |
| Labs | Learner Lab y cuatro proyectos: Cloud Data Pipeline Builder, Cloud Web Application Builder, Cloud Security Builder, Microservices & CI/CD Pipeline Builder |

### 5.1. Sistemas de Big Data (5074)

| Curso | Uso previsto | RA/CE que refuerza |
|---|---|---|
| **Data Engineering** | Curso principal del módulo: ingesta, almacenamiento, preparación, análisis y visualización de datos, con construcción de un *pipeline*. | RA1 (a-f), RA3 (a-d), RA4 (b, f) |
| **Machine Learning Foundations** | Puente con el módulo de IA: etiquetar, entrenar y desplegar un modelo con servicios gestionados (~20 h). | RA1 (b, c), RA2 (d) |
| **Cloud Data Pipeline Builder** (proyecto de laboratorio) | Proyecto final del módulo: pipeline completo sin guía paso a paso, aplicando Well-Architected. | RA1, RA3, RA4 en conjunto |
| Generative AI Foundations | Complemento ligero de IA generativa, si el calendario lo permite. | RA1 (b), RA2 (d) |
| Machine Learning for Natural Language Processing | Solo si se quiere profundizar en NLP; nivel intermedio. | RA1 (b) |

Orden recomendado dentro de Data Engineering para un grupo sin experiencia: almacenamiento y catálogo → consulta → transformación → visualización → *streaming* y procesamiento distribuido.

**Salida profesional:** Data Engineering prepara para la certificación *AWS Certified Data Engineer – Associate* (<https://aws.amazon.com/certification/certified-data-engineer-associate/>).

### 5.2. Programación de Inteligencia Artificial

| Curso | Uso previsto | RA/CE que refuerza |
|---|---|---|
| **Machine Learning Foundations** | Núcleo: servicios de IA/ML, entrenamiento y despliegue de un modelo propio (~20 h). | RA2 (a-e) |
| **Generative AI Foundations** | IA generativa, casos de uso y servicios asociados. | RA2 (a, d), RA3 (b) |
| **Machine Learning for Natural Language Processing** | NLP: problemas, tareas y soluciones (nivel intermedio, si el grupo va sobrado). | RA2 (c-e) |
| Data Engineering | Apoyo para la parte de datos del módulo (feature stores, pipelines). | RA2 (c), RA3 (a-b) |
| Cloud Data Pipeline Builder | Proyecto integrador con datos reales. | RA2, RA3 |

**Salida profesional:** *AWS Certified AI Practitioner* (<https://aws.amazon.com/certification/certified-ai-practitioner/>) y, con más recorrido, *AWS Certified Machine Learning Engineer – Associate* (<https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/>).

### 5.3. Criterios de elección

- **Un curso troncal por módulo y año**: Data Engineering en SBD, Machine Learning Foundations en PIA. Meter más cursos en el mismo curso escolar rompe la carga de trabajo.
- Los cursos de nivel Associate orientados a arquitectura, desarrollo u operaciones **no** aportan contenido de datos o de IA relevante para estos módulos.
- Antes de matricular al grupo, comprobar en el portal (<https://www.awsacademy.com/>) el número de créditos de laboratorio disponibles por curso.

## 6. Azure: descartado

Se ha intentado en cursos anteriores por varias vías (licencias asociadas a suscripciones de Windows/Office a través de *partners* de Microsoft y otras alternativas). El resultado siempre fue el mismo: las licencias figuran como disponibles pero no se puede acceder a ellas por problemas de activación. **No existe un equivalente a AWS Academy Learner Lab que sea usable en la práctica.**

Decisión: **no se vuelve a intentar Azure** para prácticas de aula salvo que aparezca una vía institucional nueva y verificada. Si se necesita explicar un concepto que solo existe en Azure, se hace como contenido `[NUBE]` teórico con capturas, sin práctica.
