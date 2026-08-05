/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

export function LogoSpinner() {
  return (
    <div className="flex flex-col items-center justify-center gap-3">
      <div
        aria-label="Cargando"
        aria-live="polite"
        role="status"
        className="size-5 animate-spin rounded-full border-2 border-orange-500 border-t-transparent"
      />
      <img
        src="/ipa-projects.png"
        alt="IPA Projects"
        className="h-auto w-[min(90vw,520px)] max-w-full rounded-2xl object-contain"
      />
    </div>
  );
}
