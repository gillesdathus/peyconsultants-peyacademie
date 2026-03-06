// ===========================================
// PEY Consultants - MongoDB Initialization Script
// ===========================================
// This script runs on first MongoDB container startup
// It creates the application database user with restricted permissions

// Read environment variables
const dbName = process.env.MONGO_INITDB_DATABASE || 'pey_consultants';
const appUser = process.env.MONGO_APP_USER || 'peyuser';
const appPassword = process.env.MONGO_APP_PASSWORD;

if (!appPassword) {
    print('ERROR: MONGO_APP_PASSWORD environment variable is required');
    quit(1);
}

// Switch to the application database
db = db.getSiblingDB(dbName);

// Create the application user with read/write permissions
db.createUser({
    user: appUser,
    pwd: appPassword,
    roles: [
        {
            role: 'readWrite',
            db: dbName
        }
    ]
});

print(`User '${appUser}' created successfully for database '${dbName}'`);

// Create initial collections with validation schemas
db.createCollection('utilisateurs', {
    validator: {
        $jsonSchema: {
            bsonType: 'object',
            required: ['id', 'email', 'password_hash', 'nom', 'prenom', 'role'],
            properties: {
                id: { bsonType: 'string' },
                email: { bsonType: 'string' },
                password_hash: { bsonType: 'string' },
                nom: { bsonType: 'string' },
                prenom: { bsonType: 'string' },
                role: { enum: ['administrateur', 'employe', 'client'] },
                client_id: { bsonType: ['string', 'null'] },
                created_at: { bsonType: 'string' }
            }
        }
    }
});

db.createCollection('clients');
db.createCollection('projets');
db.createCollection('dossiers');
db.createCollection('fichiers');
db.createCollection('documents_requis');
db.createCollection('notifications');
db.createCollection('evenements_fichier');
db.createCollection('soumissions_contact');
db.createCollection('membres_projet');
db.createCollection('messages');
db.createCollection('message_attachments');
db.createCollection('file_comments');
db.createCollection('file_approvals');

print('Collections created successfully');

// Create indexes for better query performance
db.utilisateurs.createIndex({ email: 1 }, { unique: true });
db.utilisateurs.createIndex({ id: 1 }, { unique: true });
db.clients.createIndex({ id: 1 }, { unique: true });
db.projets.createIndex({ id: 1 }, { unique: true });
db.projets.createIndex({ client_id: 1 });
db.fichiers.createIndex({ id: 1 }, { unique: true });
db.fichiers.createIndex({ project_id: 1 });
db.fichiers.createIndex({ nom_fichier_original: 'text' });
db.notifications.createIndex({ user_id: 1, lu: 1 });
db.messages.createIndex({ client_id: 1, created_at: -1 });
db.file_comments.createIndex({ file_id: 1 });
db.file_approvals.createIndex({ file_id: 1 });
db.evenements_fichier.createIndex({ created_at: -1 });

print('Indexes created successfully');
print('MongoDB initialization complete!');
