/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

import React from "react";
import { BarChart3, GitBranch, KanbanSquare, ShieldCheck } from "lucide-react";
import { AuthRoot } from "@/components/account/auth-forms/auth-root";
import type { EAuthModes } from "@/helpers/authentication.helper";
import { AuthHeader } from "./header";

type AuthBaseProps = {
  authType: EAuthModes;
};

export function AuthBase({ authType }: AuthBaseProps) {
  return (
    <div className="relative z-10 grid min-h-screen w-screen grid-cols-1 overflow-hidden bg-[#f8fafc] lg:grid-cols-2">
      <section
        data-theme="dark"
        className="relative flex min-h-screen flex-col bg-[#111111] px-6 py-6 text-white sm:px-12 lg:px-16"
      >
        <AuthHeader type={authType} />
        <div className="flex justify-center pt-8 sm:pt-10">
          <div className="rounded-2xl bg-white p-3 shadow-2xl sm:p-4">
            <img
              src="/ipa-projects.png"
              alt="IPA Projects - Plan. Build. Deliver."
              className="w-[min(82vw,430px)] object-contain"
            />
          </div>
        </div>
        <div className="flex flex-1 items-center justify-center py-10">
          <div className="w-full max-w-[24rem]">
            <AuthRoot authMode={authType} />
          </div>
        </div>
      </section>

      <section className="relative hidden min-h-screen overflow-hidden bg-gradient-to-br from-[#ff7a45] via-[#f45112] to-[#35151a] px-10 py-10 text-white lg:flex lg:flex-col">
        <div className="pointer-events-none absolute inset-0 opacity-20 [background-image:linear-gradient(rgba(255,255,255,0.3)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.3)_1px,transparent_1px)] [background-size:42px_42px]" />
        <div className="relative mt-28 max-w-[34rem]">
          <p className="text-xs font-medium uppercase tracking-[0.35em] text-white/80">Agile delivery, reimagined</p>
          <h1 className="mt-4 text-5xl font-bold leading-[0.98] tracking-tight xl:text-6xl">
            Plan. Build.
            <br />
            Deliver.
          </h1>
          <p className="mt-6 max-w-[30rem] text-lg leading-8 text-white/90">
            The Agile workspace for modern engineering teams - sprints, boards, workflows and reports, all in one place.
          </p>
        </div>

        <div className="relative mt-auto space-y-4 pb-2 text-sm text-white/90">
          {[
            { icon: GitBranch, label: "Custom workflows per project" },
            { icon: KanbanSquare, label: "Live sprint board with drag & drop" },
            { icon: BarChart3, label: "Burndown, velocity & CFD reports" },
            { icon: ShieldCheck, label: "Enterprise RBAC & multi-tenant" },
          ].map(({ icon: Icon, label }) => (
            <div className="flex items-center gap-3" key={label}>
              <span className="grid size-8 place-items-center rounded-xl bg-white/15 text-orange-100">
                <Icon size={16} strokeWidth={2} />
              </span>
              <span>{label}</span>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
