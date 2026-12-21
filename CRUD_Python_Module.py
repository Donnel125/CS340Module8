"""Reusable MongoDB CRUD operations for the AAC animal collection."""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """Connect to the AAC animals collection and expose CRUD operations."""

    def __init__(self, username, password, host="localhost", port=27017):
        # Authenticate against admin, where the aacuser account was created.
        self.client = MongoClient(
            host=host,
            port=port,
            username=username,
            password=password,
            authSource="admin",
            serverSelectionTimeoutMS=5000,
        )
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        """Insert one dictionary; return True on success, otherwise False."""
        if not isinstance(data, dict) or not data:
            return False
        try:
            result = self.collection.insert_one(data)
            return result.acknowledged and result.inserted_id is not None
        except PyMongoError as error:
            print(f"Create operation failed: {error}")
            return False

    def read(self, query):
        """Return all matching documents as a list, or [] on failure."""
        if not isinstance(query, dict):
            return []
        try:
            # find() returns a cursor; list() consumes it into reusable results.
            return list(self.collection.find(query))
        except PyMongoError as error:
            print(f"Read operation failed: {error}")
            return []

    def update(self, query, data):
        """Return the number of matching documents actually modified."""
        # Require a nonempty filter to prevent accidental bulk changes.
        if not isinstance(query, dict) or not query:
            return 0
        if not isinstance(data, dict) or not data:
            return 0
        try:
            return self.collection.update_many(query, {"$set": data}).modified_count
        except PyMongoError as error:
            print(f"Update operation failed: {error}")
            return 0

    def delete(self, query):
        """Return the number of matching documents removed."""
        # Reject empty filters to protect the collection.
        if not isinstance(query, dict) or not query:
            return 0
        try:
            return self.collection.delete_many(query).deleted_count
        except PyMongoError as error:
            print(f"Delete operation failed: {error}")
            return 0

    def close(self):
        """Release the MongoDB connection."""
        self.client.close()
