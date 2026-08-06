import { useParams } from "next/navigation";
import { EUserWorkspaceRoles } from "@plane/types";

import { useUserPermissions } from "./user-permissions";

export const useWorkspacePermissions = () => {
  const { workspaceSlug } = useParams();
  const { workspaceInfoBySlug } = useUserPermissions();
  const workspace = workspaceInfoBySlug(workspaceSlug?.toString() ?? "");
  const isWorkspaceAdmin = workspace?.role === EUserWorkspaceRoles.ADMIN;

  return {
    canCreateProjects: isWorkspaceAdmin,
    canDeleteProjects: isWorkspaceAdmin,
    canManageMembers: isWorkspaceAdmin,
  };
};
