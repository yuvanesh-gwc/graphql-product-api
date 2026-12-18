class GraphQLVersionMiddleware:
    
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and scope["path"] == "/graphql":
            headers = dict(scope["headers"])
            version = headers.get(b"x-api-version", b"1").decode()
            target = "/graphql/v2" if version == "2" else "/graphql/v1"
            scope = dict(scope)
            scope["path"] = target
            scope["raw_path"] = target.encode()
        await self.app(scope, receive, send)