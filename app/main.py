from movie_rating import ai_score

def main():
    comment="剛看完這部電影，真的超出我預期！😆 劇情節奏很緊湊，角色設定也很有層次，尤其是主角的心理描寫，感覺很真實。配樂也超帶感，每個轉折都讓我心跳加速❤️ 不過後半段有點拖沓，如果能再精簡可能更完美。整體來說絕對值得一看！"
    result=ai_score(comment)
    print("result:",result)

if __name__ == '__main__':
    main()