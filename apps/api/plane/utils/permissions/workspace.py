# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only
# See the LICENSE file for details.

from functools import wraps

from rest_framework import status
from rest_framework.permissions import BasePermission, SAFE_METHODS
from rest_framework.response import Response

from plane.db.models import Workspace, WorkspaceMember
from plane.db.models.project import ROLE


Admin = 20
Member = 15
Guest = 5


class WorkSpaceBasePermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_anonymous:
            return False
        if request.method == "POST":
            return True
        if request.method in SAFE_METHODS:
            return True
        if request.method in ["PUT", "PATCH"]:
            return WorkspaceMember.objects.filter(
                member=request.user, workspace__slug=view.workspace_slug, role__in=[Admin, Member], is_active=True
            ).exists()
        if request.method == "DELETE":
            return WorkspaceMember.objects.filter(
                member=request.user, workspace__slug=view.workspace_slug, role=Admin, is_active=True
            ).exists()


class WorkspaceOwnerPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_anonymous:
            return False
        return WorkspaceMember.objects.filter(
            workspace__slug=view.workspace_slug, member=request.user, role=Admin, is_active=True
        ).exists()


class WorkSpaceAdminPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_anonymous:
            return False
        return WorkspaceMember.objects.filter(
            member=request.user, workspace__slug=view.workspace_slug, role__in=[Admin, Member], is_active=True
        ).exists()


class WorkspaceEntityPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_anonymous:
            return False
        if request.method in SAFE_METHODS:
            return WorkspaceMember.objects.filter(
                workspace__slug=view.workspace_slug, member=request.user, is_active=True
            ).exists()
        return WorkspaceMember.objects.filter(
            member=request.user, workspace__slug=view.workspace_slug, role__in=[Admin, Member], is_active=True
        ).exists()


class WorkspaceViewerPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_anonymous:
            return False
        return WorkspaceMember.objects.filter(
            member=request.user, workspace__slug=view.workspace_slug, is_active=True
        ).exists()


class WorkspaceUserPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_anonymous:
            return False
        return WorkspaceMember.objects.filter(
            member=request.user, workspace__slug=view.workspace_slug, is_active=True
        ).exists()


WORKSPACE_PERMISSION_DENIED = {"detail": "You do not have permission to perform this action."}


def _has_workspace_role(user, workspace, allowed_roles):
    if not user.is_authenticated:
        return False
    return WorkspaceMember.objects.filter(
        workspace=workspace, member=user, role__in=allowed_roles, is_active=True
    ).exists()


def can_create_projects(user, workspace):
    return _has_workspace_role(user, workspace, [ROLE.ADMIN.value])


def can_delete_projects(user, workspace):
    return _has_workspace_role(user, workspace, [ROLE.ADMIN.value])


def can_manage_members(user, workspace):
    return _has_workspace_role(user, workspace, [ROLE.ADMIN.value])


def require_workspace_permission(permission):
    def decorator(view_func):
        @wraps(view_func)
        def wrapped(instance, request, *args, **kwargs):
            workspace = Workspace.objects.filter(slug=kwargs.get("slug")).first()
            if workspace is None or not permission(request.user, workspace):
                return Response(WORKSPACE_PERMISSION_DENIED, status=status.HTTP_403_FORBIDDEN)
            return view_func(instance, request, *args, **kwargs)

        return wrapped

    return decorator
