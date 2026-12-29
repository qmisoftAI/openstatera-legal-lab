// OpenStatera Legal Lab: modified 2026-12-29; based on RTR aia-rag. See FORK-CHANGES.md.
/// <reference types="@angular/localize" />

import { bootstrapApplication } from "@angular/platform-browser";
import { appConfig } from "./app/app.config";
import { AppComponent } from "./app/app.component";



bootstrapApplication(AppComponent, appConfig).catch((err) =>
  console.error(err)
);
