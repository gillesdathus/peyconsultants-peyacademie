"""
PEY Consultants - Routers Package
"""
from routers.cms_router import cms_router, cms_public_router
from routers.academy_router import academy_router, academy_public_router
from routers.search_router import search_router

__all__ = [
    'cms_router', 'cms_public_router',
    'academy_router', 'academy_public_router',
    'search_router',
]
