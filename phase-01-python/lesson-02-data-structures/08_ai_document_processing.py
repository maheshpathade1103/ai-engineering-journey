
# ==========================================
# AI DOCUMENT PROCESSING SYSTEM
# ==========================================

# LIST: Stores documents in processing order.

documents = [
    {
        "id": 101,
        "name": "report.pdf",
        "format": "pdf",
        "status": "processed",
        "pages": 25
    },
    {
        "id": 102,
        "name": "invoice.docx",
        "format": "docx",
        "status": "failed",
        "pages": 5
    },
    {
        "id": 103,
        "name": "manual.pdf",
        "format": "pdf",
        "status": "processed",
        "pages": 50
    },
    {
        "id": 104,
        "name": "notes.txt",
        "format": "txt",
        "status": "pending",
        "pages": 2
    },
    {
        "id": 101,
        "name": "report-copy.pdf",
        "format": "pdf",
        "status": "pending",
        "pages": 25
    }
]


# SET: Stores supported formats.

supported_formats = {"pdf", "docx", "txt"}


# SET: Tracks unique processed document IDs.

processed_ids = set()


# DICTIONARY: Stores processing status by document ID.

processing_status = {}


# Process documents

for doc in documents:

    document_id = doc["id"]
    file_format = doc["format"]

    if file_format not in supported_formats:
        status = "unsupported"

    elif doc["status"] == "processed":
        status = "success"
        processed_ids.add(document_id)

    elif doc["status"] == "failed":
        status = "failed"

    else:
        status = "pending"

    processing_status[document_id] = status


# Filter successful documents.

successful_documents = [
    doc
    for doc in documents
    if doc["status"] == "processed"
]


# Calculate total pages.

total_pages = sum(
    doc["pages"]
    for doc in successful_documents
)


# Calculate statistics.

statistics = {
    "total_documents": len(documents),
    "unique_document_ids": len(set(doc["id"] for doc in documents)),
    "successful": sum(
        1 for doc in documents
        if doc["status"] == "processed"
    ),
    "failed": sum(
        1 for doc in documents
        if doc["status"] == "failed"
    ),
    "pending": sum(
        1 for doc in documents
        if doc["status"] == "pending"
    ),
    "total_pages_processed": total_pages
}


# Display results.

print("\n========== DOCUMENT PROCESSING REPORT ==========")

print("\nUnique processed IDs:", processed_ids)

print("\nProcessing status by ID:", processing_status)

print("\nSuccessful documents:")

for doc in successful_documents:
    print(doc["name"])

print("\nStatistics:")

for key, value in statistics.items():
    print(f"{key}: {value}")


# Complexity reference:
#
# List index access: O(1)
# List search: O(n)
# Set membership: O(1) average
# Dictionary lookup: O(1) average
# Iteration: O(n)
#
# Note: The above is a learning example. In production,
# duplicate IDs need an explicit policy, and processing
# status should be tracked per unique document record.
