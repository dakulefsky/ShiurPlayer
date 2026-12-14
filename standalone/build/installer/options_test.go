package main

import "testing"

func TestSuiteSilentSetupOptions(t *testing.T) {
	o, e := parseSetupArgs([]string{"--silent", "--no-launch"})
	if e != nil || !o.Silent || !o.NoLaunch || o.UpdatePID != 0 {
		t.Fatalf("%+v %v", o, e)
	}
	o, e = parseSetupArgs([]string{"--update", "123"})
	if e != nil || o.UpdatePID != 123 || o.Silent || o.NoLaunch {
		t.Fatalf("%+v %v", o, e)
	}
	for _, args := range [][]string{{"--update"}, {"--update", "-1"}, {"--update", "123", "--update", "456"}, {"--unknown"}} {
		if _, err := parseSetupArgs(args); err == nil {
			t.Fatalf("accepted %v", args)
		}
	}
}
