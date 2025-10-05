
package main

import (
    "flag"
    "fmt"
    "os/exec"
)

func main() {
    open := flag.String("open", "", "open target (grafana, results)")
    flag.Parse()

    if *open == "results" {
        fmt.Println("Opening results folder...")
        cmd := exec.Command("bash", "-lc", "ls -l results || echo 'no results yet'")
        out, _ := cmd.CombinedOutput()
        fmt.Println(string(out))
        return
    }
    fmt.Println("guardian: use --open results | grafana (todo)")
}
