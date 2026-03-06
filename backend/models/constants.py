"""
PEY Consultants - Constants & Enums
"""

class UserRole:
    ADMIN = "administrateur"
    EMPLOYEE = "employe"
    CLIENT = "client"

class FileStatus:
    RECEIVED = "recu"
    IN_REVIEW = "en_cours_revision"
    APPROVED = "approuve"
    REJECTED = "refuse"
    TO_COMPLETE = "a_completer"

class EventType:
    UPLOAD = "televersement"
    DOWNLOAD = "telechargement"
    STATUS_CHANGE = "changement_statut"
    DELETE = "suppression"
    VERSION_UPDATE = "nouvelle_version"
    REQUIRED_DOC_CREATED = "document_requis_cree"
    REQUIRED_DOC_UPLOADED = "document_requis_televerse"
    MESSAGE_SENT = "message_envoye"
    MESSAGE_RECEIVED = "message_recu"
    COMMENT_ADDED = "commentaire_ajoute"
    APPROVAL_GRANTED = "approbation_accordee"
    APPROVAL_REJECTED = "approbation_refusee"
    CORRECTIONS_REQUESTED = "corrections_demandees"
    PROJECT_ARCHIVED = "projet_archive"
    FILE_ARCHIVED = "fichier_archive"
    PROJECT_RESTORED = "projet_restaure"
    FILE_RESTORED = "fichier_restaure"
