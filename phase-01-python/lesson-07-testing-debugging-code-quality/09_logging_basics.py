import logging


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def process_document(document_name):
    logger.info("Starting document processing")

    if not document_name:
        logger.error("Document name is missing")
        raise ValueError("Document name is required")

    logger.debug("Processing document: %s", document_name)

    logger.info("Document processing completed")


process_document("report.pdf")