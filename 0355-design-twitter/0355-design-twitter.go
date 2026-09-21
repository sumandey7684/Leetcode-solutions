package main

import "container/heap"

type Tweet struct {
	time, id int
}

type Node struct {
	time, id, user, idx int
}

type MaxHeap []Node

func (h MaxHeap) Len() int           { return len(h) }
func (h MaxHeap) Less(i, j int) bool { return h[i].time > h[j].time }
func (h MaxHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }

func (h *MaxHeap) Push(x interface{}) {
	*h = append(*h, x.(Node))
}

func (h *MaxHeap) Pop() interface{} {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[:n-1]
	return x
}

type Twitter struct {
	time  int
	tweets map[int][]Tweet
	follow map[int]map[int]bool
}

func Constructor() Twitter {
	return Twitter{
		tweets: make(map[int][]Tweet),
		follow: make(map[int]map[int]bool),
	}
}

func (t *Twitter) PostTweet(userId int, tweetId int) {
	t.tweets[userId] = append(t.tweets[userId], Tweet{t.time, tweetId})
	t.time++
}

func (t *Twitter) GetNewsFeed(userId int) []int {
	h := &MaxHeap{}
	heap.Init(h)

	users := t.follow[userId]
	for u := range users {
		if a := t.tweets[u]; len(a) > 0 {
			i := len(a) - 1
			heap.Push(h, Node{a[i].time, a[i].id, u, i})
		}
	}

	if a := t.tweets[userId]; len(a) > 0 {
		if !users[userId] {
			i := len(a) - 1
			heap.Push(h, Node{a[i].time, a[i].id, userId, i})
		}
	}

	res := make([]int, 0, 10)
	for h.Len() > 0 && len(res) < 10 {
		n := heap.Pop(h).(Node)
		res = append(res, n.id)

		if n.idx > 0 {
			n.idx--
			x := t.tweets[n.user][n.idx]
			n.time, n.id = x.time, x.id
			heap.Push(h, n)
		}
	}

	return res
}

func (t *Twitter) Follow(followerId int, followeeId int) {
	if t.follow[followerId] == nil {
		t.follow[followerId] = make(map[int]bool)
	}
	t.follow[followerId][followeeId] = true
}

func (t *Twitter) Unfollow(followerId int, followeeId int) {
	if t.follow[followerId] != nil {
		delete(t.follow[followerId], followeeId)
	}
}