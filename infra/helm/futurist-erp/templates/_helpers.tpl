{{- define "futurist-erp.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "futurist-erp.fullname" -}}
{{- include "futurist-erp.name" . -}}
{{- end -}}
