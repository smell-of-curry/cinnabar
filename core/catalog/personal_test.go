package catalog

import (
	"context"
	"testing"
)

func TestPersonalBuildDropsEngagementBeforeDiscovery(t *testing.T) {
	for _, kind := range []string{"Impression", "ControlImpression", "Click", "Dismiss", "NewMetric"} {
		if err := ReportMessageEvent(context.Background(), nil, nil, MessageEvent{Type: kind}); err != nil {
			t.Fatalf("attempted to report %q: %v", kind, err)
		}
	}
	for _, kind := range []string{"ReadAll", "DeleteAllRead", "Delete"} {
		if err := ReportMessageEvent(context.Background(), nil, nil, MessageEvent{Type: kind}); err != errNoAccount {
			t.Fatalf("lost explicit inbox action %q: %v", kind, err)
		}
	}
}
