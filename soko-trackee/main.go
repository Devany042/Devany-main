package main

import (
	"encoding/json"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type Item struct {
	Name   string `json:"name"`
	Price  int    `json:"price"`
	Market string `json:"market"`
}

func loadItems() []Item {
	data, err := os.ReadFile("prices.json")
	if err != nil {
		return []Item{}
	}
	var items []Item
	json.Unmarshal(data, &items)
	return items
}

func saveItems(items []Item) {
	data, _ := json.MarshalIndent(items, "", "  ")
	os.WriteFile("prices.json", data, 0644)
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Usage:")
		fmt.Println("  go run . add unga 185 Kisumu")
		fmt.Println("  go run . list")
		fmt.Println("  go run . search unga")
		fmt.Println("  go run . total")
		return
	}

	cmd := os.Args[1]
	items := loadItems()

	if cmd == "add" {
		if len(os.Args) < 5 {
			fmt.Println("Usage: go run . add <name> <price> <market>")
			return
		}
		price, _ := strconv.Atoi(os.Args[3])
		items = append(items, Item{Name: os.Args[2], Price: price, Market: os.Args[4]})
		saveItems(items)
		fmt.Println("Added:", os.Args[2], price, os.Args[4])
	}

	if cmd == "list" {
		if len(items) == 0 {
			fmt.Println("No items yet. Add one first.")
			return
		}
		for _, it := range items {
			fmt.Printf("%s - KES %d - %s\n", it.Name, it.Price, it.Market)
		}
	}

	if cmd == "search" {
		if len(os.Args) < 3 {
			fmt.Println("Usage: go run . search <name>")
			return
		}
		found := false
		for _, it := range items {
			if strings.Contains(strings.ToLower(it.Name), strings.ToLower(os.Args[2])) {
				fmt.Printf("%s - KES %d - %s\n", it.Name, it.Price, it.Market)
				found = true
			}
		}
		if !found {
			fmt.Println("Not found:", os.Args[2])
		}
	}

	if cmd == "total" {
		total := 0
		for _, it := range items {
			total += it.Price
		}
		fmt.Println("Total: KES", total)
	}
}
