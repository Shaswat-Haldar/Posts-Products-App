class AppRouter:
    """
    A router to control all database operations on models in the
    users_posts and products applications.
    """
    route_app_labels = {'users_posts', 'products'}

    def db_for_read(self, model, **hints):
        if model._meta.app_label == 'users_posts':
            return 'default'
        elif model._meta.app_label == 'products':
            return 'products_db'
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label == 'users_posts':
            return 'default'
        elif model._meta.app_label == 'products':
            return 'products_db'
        return None

    def allow_relation(self, obj1, obj2, **hints):
        # Allow relations if both models belong to the same app
        if obj1._meta.app_label == obj2._meta.app_label:
            return True
        
        # Block relations involving our apps if they span different apps
        if obj1._meta.app_label in self.route_app_labels or obj2._meta.app_label in self.route_app_labels:
            return False

        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == 'users_posts':
            return db == 'default'
        elif app_label == 'products':
            return db == 'products_db'
        
        # for other apps (auth, contenttypes, admin, sessions) route them to default
        return db == 'default'
