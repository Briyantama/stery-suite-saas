package gen_test

import (
	"slices"
	"sort"
	"testing"

	"google.golang.org/grpc"
	"google.golang.org/protobuf/reflect/protoreflect"

	platformv1 "github.com/Briyantama/stery-suite-saas/gen/go/stery/platform/v1"
	productv1 "github.com/Briyantama/stery-suite-saas/gen/go/stery/product/v1"
)

func methodNames(desc grpc.ServiceDesc) []string {
	names := make([]string, 0, len(desc.Methods))
	for _, m := range desc.Methods {
		names = append(names, m.MethodName)
	}
	sort.Strings(names)
	return names
}

func field(t *testing.T, msg protoreflect.Message, name string) protoreflect.FieldDescriptor {
	t.Helper()
	fd := msg.Descriptor().Fields().ByName(protoreflect.Name(name))
	if fd == nil {
		t.Fatalf("%s has no field %q", msg.Descriptor().FullName(), name)
	}
	return fd
}

func TestServices_exposeExactRPCs(t *testing.T) {
	tests := []struct {
		name string
		desc grpc.ServiceDesc
		want []string
	}{
		{"SessionService", platformv1.SessionService_ServiceDesc, []string{"Introspect", "Revoke", "SetAttribute"}},
		{"EntitlementService", platformv1.EntitlementService_ServiceDesc, []string{"Check", "GetSnapshot", "ReportUsage"}},
		{"IntegrationService", platformv1.IntegrationService_ServiceDesc, []string{"Publish"}},
		{"NotificationService", platformv1.NotificationService_ServiceDesc, []string{"Send"}},
		{"AuditService", platformv1.AuditService_ServiceDesc, []string{"Record"}},
		{"LinkService", platformv1.LinkService_ServiceDesc, []string{"Confirm", "GetStatus"}},
		{"DeliveryService", productv1.DeliveryService_ServiceDesc, []string{"Deliver"}},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			got := methodNames(tc.desc)
			if !slices.Equal(got, tc.want) {
				t.Fatalf("%s methods = %v, want %v", tc.name, got, tc.want)
			}
		})
	}
}

func TestCheckResponse_limitValueHasOptionalPresence(t *testing.T) {
	msg := (&platformv1.CheckResponse{}).ProtoReflect()

	if !field(t, msg, "limit_value").HasPresence() {
		t.Error("CheckResponse.limit_value must track presence (proto3 optional)")
	}
	for _, name := range []string{"allowed", "version"} {
		field(t, msg, name)
	}
}

func TestEventEnvelope_carriesRequiredFields(t *testing.T) {
	msg := (&platformv1.EventEnvelope{}).ProtoReflect()

	for _, name := range []string{
		"event_id",
		"event_type",
		"org_id",
		"store_id",
		"actor_id",
		"occurred_at",
		"schema_version",
		"payload_json",
	} {
		field(t, msg, name)
	}
}

func TestIntrospectResponse_carriesActiveProductAccessAndPrincipal(t *testing.T) {
	msg := (&platformv1.IntrospectResponse{}).ProtoReflect()

	for _, name := range []string{"active", "product_access", "principal"} {
		field(t, msg, name)
	}
}
