package main

import (
	"fmt"
	"strconv"
)

type setupOptions struct {
	Silent, NoLaunch bool
	UpdatePID        int
}

func parseSetupArgs(args []string) (setupOptions, error) {
	var result setupOptions
	for i := 0; i < len(args); i++ {
		switch args[i] {
		case "--silent":
			result.Silent = true
		case "--no-launch":
			result.NoLaunch = true
		case "--update":
			if result.UpdatePID != 0 || i+1 >= len(args) {
				return result, fmt.Errorf("Invalid update process.")
			}
			i++
			pid, err := strconv.Atoi(args[i])
			if err != nil || pid <= 0 {
				return result, fmt.Errorf("Invalid update process.")
			}
			result.UpdatePID = pid
		default:
			return result, fmt.Errorf("Unknown setup option: %s", args[i])
		}
	}
	return result, nil
}
